# Build or refresh a field list

Depth to match: `fields/game-dev.md`, about 345 terms in 17 categories.

## 1. Draft from what you know

Split the field the way its specialists divide their work, into 12 or more categories, craft first. Under each, write every term a specialist would say to a colleague: techniques, measures, defects, materials, controls, settings. Draft about 400, since some will fall at the check. Skip company names, job titles, marketing phrases, replaced terms, and everyday words an outsider already knows (Duration, Tip, Rug).

## 2. Find 15 or more sources

Search the web for pages that between them hold those terms. One good glossary covers dozens, so look for glossaries first. Cover all four kinds:

- the standards body, trade association or reference glossary
- the docs or manual of the tools that lead the field
- named, respected practitioners or studios explaining their craft
- something published in the last 12 months on what has changed, so replaced terms are caught

Add the terms these pages have that your draft missed. Use pages that open without a login and show their text without a browser, because the checker downloads them. Sales pages and "top 10 buzzwords" posts are not sources, and Wikipedia may carry at most half the terms: it shows a word exists, not that leading people use it.

Write `fields/<field>.md`, one term per line, with an abbreviation or other name in brackets. Put the strongest sources first and leave the source numbers off the terms:

```markdown
# SEO

Researched: 2026-12-17

## Crawling & Indexing
- Crawl Budget
- Canonical Tag (rel=canonical)

## Sources
[1] Google Search Central, crawl budget: https://example.org/page
[2] ...
```

## 3. Check it

```
python scripts/check_list.py --assign references/fields/<field>.md
```

It downloads every source, writes beside each term the number of the first page that has it (`- Crawl Budget [1]`), and reports every term found on none. For those, find a page that has the term, correct the term to the name the field uses, or delete it. For a page it cannot open, use another source. Run it again until it passes: 300 terms, 12 categories, every term on a page, no more than half on Wikipedia.
