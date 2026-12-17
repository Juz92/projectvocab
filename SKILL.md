---
name: projectvocab
description: Expert vocabulary for any field, turned into a stronger prompt. Works out the field and goal, picks the few specialist terms that change the result, and hands them to be-delusional. Use for /projectvocab, "project vocab", "buzzwords for this", or "what would a pro call this".
---

# Project vocab

A specialist's word carries a whole standard of work with it: "coyote time" gets a better jump than "make jumping feel good". Find the words a top specialist would use for this goal, keep only the ones that change the result, and hand them to `be-delusional`.

The input is whatever follows `/projectvocab`. If nothing follows, use the user's latest request in the conversation.

## 1. Name the field and the goal

Read the conversation, then the project files (README, package manifest, folder names, recent commits) when there is a project. Write down:

- **Field**: the trade whose specialists would judge this work. A video about coffee is video creation.
- **Goal**: what the user wants, in their words, with every limit they gave.

Ask one question only when two fields would lead to different work and nothing in the conversation or files settles it.

## 2. Get the field's list

Lists live in `references/fields/`, one file per field. Use the file that covers the field when its `Researched` date is under six months old. `game-dev.md` is the user's own list: use it whatever its date, and add to it, never remove from it.

Otherwise follow [`references/build-a-list.md`](references/build-a-list.md) to make or refresh one. This step is done when `scripts/check_list.py` passes on that file (the user's own game list is exempt).

## 3. Pick 12 or fewer

**Think as the specialist first.** Name the four to six sides of the finished work its audience will notice (a platformer's jump: physics, forgiveness, landing feedback, sound, camera, level). For each side, ask what a top specialist would say to the person building it, and find that word in the list. When the right word is missing from the list, find a source, add it and run the checker again: the list serves the pick.

**Then cut.** A term stays only if all six hold:

1. **It serves the goal.** You can finish the sentence "without this, the audience would notice…".
2. **It changes the result.** A competent builder given only the goal would probably skip it or get it wrong. Format and hygiene items (file settings, meta tags, contrast minimums) are what they would do anyway; keep one only when the goal hangs on it.
3. **It sharpens, and adds no feature.** It says how to do something the user asked for.
4. **It is checkable.** Someone can look at, measure or run the finished work and say yes or no.
5. **It is right, here and now.** Open its source and copy into your notes the sentence that gives the meaning, and the sentence behind any number. No sentence means the page is not a source for it: find one that is. Credit the page with what that sentence says and nothing more. Confirm the field has not replaced the term, and that the number belongs to this kind of work: broadcast TV loudness is wrong for YouTube.
6. **It can be delivered honestly.** The builder has only what the user gave. "First-hand experience" or "social proof" makes a builder invent an author or a review, so use one only when the user can supply the real thing.

Where several terms are rival ways to do one job, keep the one that suits this project. Every side of the work has at least one term, or a reason it needs none.

For each survivor write: what it means in plain English, what it changes in this work, how to check it was done (with a number where the field has one), and its source link.

## 4. Hand over to be-delusional

Invoke the `be-delusional` skill (it may be listed as `be-delusional:be-delusional`). With no skill tool, read `../be-delusional/SKILL.md` and follow it. It loads instructions; you do the rewrite. Pass the goal and limits in the user's words, then the survivors with what each changes and its check.

Write the full, ambitious brief the goal deserves: the picture of the finished work, the 10x target, the invariant, the proof. The terms sharpen that brief where they belong in it. They are not its outline, and a numbered list of terms is a glossary, not a brief.

## 5. Check the prompt

Fix the prompt until all of these hold:

- Read without the terms, it is still a stronger brief than the user's request: someone could picture the finished work.
- It briefs every side named in step 3 with equal ambition, including sides no term landed on. A great jump is wasted on a flat level: say what makes the audience use and notice the thing the terms improve.
- Every survivor is in it, in plain words, tied to what it changes and its check. One that reads as decoration gets cut here.
- Any other specialist term in it has passed the six tests in step 3, and the total is still 12 or fewer.
- The goal, limits and deliverable are the user's. Creative direction for what they asked for stays; new features and extra deliverables go.
- Every number has a source, comes from the user, or is marked in the prompt as a target.
- The prompt states no fact about the user they did not give (their platform, prices, name, credentials). It tells the builder to find it out, or to leave a placeholder the user cannot miss, and to invent nothing.
- Every claim about what a company or tool does today was looked up in this run.
- The checks agree with each other, and the builder can run each one on the finished work. The proof takes a fraction of the build time and leaves nothing on show in the finished work: debug readouts and test modes are off by default.

## 6. Show the user

1. One line: the field and the goal you read.
2. A table of the survivors: term, plain English, what it changes, how to check. Link each term to its source.
3. The prompt in one fenced block, ready to paste.
4. One line offering to run it.

Leave out be-delusional's four working answers and the terms you cut. Wait for the user before running the prompt.
