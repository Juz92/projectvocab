"""Check a field list: every term must appear on the source page it cites.

python check_list.py [--assign] <field.md>   exit 0 = pass, 1 = something to fix
  --assign writes beside each term the first source page that has it, Wikipedia last
python check_list.py --self-test
"""
import gzip
import html
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

MIN_TERMS, MIN_CATEGORIES = 300, 12
TERM = re.compile(r"^- (.+?)(?:\s+\[(\d+)\])?\s*$")
SOURCE = re.compile(r"^\[(\d+)\]\s.*?(https?://\S+)\s*$")


def norm(text):
    """Lower-case words only, so hyphens, case and simple plurals do not matter."""
    words = re.findall(r"[^\W_]+", html.unescape(text).lower().replace("’", "").replace("'", ""))
    return " " + " ".join(w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w for w in words) + " "


def names(term):
    """The term itself, its bracketed other name, and each side of a slash.

    A bracketed abbreviation of three letters or fewer matches too much by accident to count alone.
    """
    out = [re.sub(r"\(.*?\)", " ", term), *(b for b in re.findall(r"\((.*?)\)", term) if len(b) > 3)]
    out += [part for name in out for part in re.split(r"\s/\s", name)]
    return {norm(n) for n in out} - {"  ", " "}


def parse(text):
    terms, sources, category = [], {}, None
    for line in text.splitlines():
        if line.startswith("## "):
            category = line[3:].strip()
        elif m := SOURCE.match(line):
            sources[m[1]] = m[2]
        elif category != "Sources" and (m := TERM.match(line)):
            terms.append((category, m[1], m[2]))
    return terms, sources


def page_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept-Encoding": "gzip"})
    with urllib.request.urlopen(req, timeout=40) as r:
        raw = r.read()
        if r.headers.get("Content-Encoding") == "gzip":
            raw = gzip.decompress(raw)
        if raw[:4] == b"%PDF":
            raise ValueError("PDF, use a web page")
        body = raw.decode(r.headers.get_content_charset() or "utf-8", "replace")
    body = re.sub(r"(?is)<(script|style|nav|footer)\b.*?</\1>", " ", body)
    return norm(re.sub(r"<[^>]+>", " ", body))


def check(text, fetch=page_text, assign=False):
    """Return (text, terms, sources, problems); text changes only with assign."""
    terms, sources = parse(text)
    problems, pages = [], {}

    def get(item):
        try:
            return item[0], fetch(item[1]), None
        except Exception as e:
            return item[0], None, f"{type(e).__name__}: {e}"

    with ThreadPoolExecutor(8) as pool:
        for sid, body, err in pool.map(get, sources.items()):
            pages[sid] = body
            if err:
                problems.append(f"SOURCE [{sid}] did not open: {sources[sid]} ({err})")
    if assign:
        lines, category = text.splitlines(), None
        ranked = sorted(pages, key=lambda s: "wikipedia.org" in sources[s])
        for i, line in enumerate(lines):
            category = line[3:].strip() if line.startswith("## ") else category
            if category != "Sources" and (m := TERM.match(line)):
                hit = next((s for s in ranked if pages[s] and any(n in pages[s] for n in names(m[1]))), None)
                lines[i] = f"- {m[1]}" + (f" [{hit}]" if hit else "")
        text = "\n".join(lines) + "\n"
        terms, _ = parse(text)
    seen = set()
    for _, term, sid in terms:
        if norm(term) in seen:
            problems.append(f"DUPLICATE {term}")
        seen.add(norm(term))
        if sid is None:
            problems.append(f"NO SOURCE {term}")
        elif sid not in sources:
            problems.append(f"UNKNOWN SOURCE [{sid}] {term}")
        elif pages[sid] is not None and not any(n in pages[sid] for n in names(term)):
            problems.append(f"NOT ON PAGE [{sid}] {term}")
    return text, terms, sources, problems


def thin(terms, sources):
    categories = len({c for c, _, _ in terms})
    wiki = sum("wikipedia.org" in sources.get(sid, "") for _, _, sid in terms)
    if wiki > len(terms) / 2:
        return [f"TOO MUCH WIKIPEDIA: {wiki} of {len(terms)} terms; add trade sources and run --assign"]
    if len(terms) < MIN_TERMS or categories < MIN_CATEGORIES:
        return [f"TOO THIN: needs {MIN_TERMS} terms in {MIN_CATEGORIES} categories"]
    return []


def self_test():
    text = ("# X\n## A\n- Crawl Budgets [1]\n- Canonical Tag (rel=canonical) [1]\n- Made Up Thing [1]\n"
            "- Bare\n- Crawl budget [2]\n- Gone [3]\n## Sources\n[1] P: https://a.test/\n[3] Q: https://b.test/\n")

    def fetch(url):
        if "b.test" in url:
            raise OSError("403")
        return norm("The crawl-budget and rel=canonical hint")

    _, terms, sources, problems = check(text, fetch)
    assert len(terms) == 6 and len(sources) == 2
    assert [p.split(" (")[0] for p in problems] == [
        "SOURCE [3] did not open: https://b.test/", "NOT ON PAGE [1] Made Up Thing", "NO SOURCE Bare",
        "DUPLICATE Crawl budget", "UNKNOWN SOURCE [2] Crawl budget"], problems
    fixed, _, _, problems = check(text, fetch, assign=True)
    assert "- Crawl budget [1]" in fixed and "- Bare\n" in fixed and "- Gone\n" in fixed
    assert "NO SOURCE Gone" in problems
    assert names("Ambient Occlusion (AO)") == {" ambient occlusion "}
    assert thin(terms, {}) and not thin([(i % 12, "t", "1") for i in range(300)], {"1": "https://a.test"})
    assert "WIKIPEDIA" in thin([(i % 12, "t", "1") for i in range(300)], {"1": "https://en.wikipedia.org/wiki/T"})[0]
    print("self-test passed")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:] == ["--self-test"]:
        self_test()
    elif len(sys.argv) in (2, 3) and sys.argv[1:-1] in ([], ["--assign"]):
        path, assign = Path(sys.argv[-1]), len(sys.argv) == 3
        text, terms, sources, problems = check(path.read_text(encoding="utf-8"), assign=assign)
        if assign:
            path.write_text(text, encoding="utf-8", newline="\n")
        problems += thin(terms, sources)
        print("\n".join(problems))
        print(f"{len(terms)} terms, {len({c for c, _, _ in terms})} categories, {len(sources)} sources, {len(problems)} problems")
        sys.exit(bool(problems))
    else:
        sys.exit(__doc__)
