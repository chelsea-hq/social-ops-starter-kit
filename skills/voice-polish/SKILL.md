---
name: voice-polish
description: Edit a draft to remove machine-writing tells while keeping every fact, claim, and structural choice intact.
argument-hint: "[draft path]"
---

# Voice Polish

An edit pass, not a review. `content-qa` judges whether a draft is ready;
voice-polish fixes how the writing sounds. Run polish first, QA after.

Read `brand/voice-guide.md` and the draft, then remove the common
machine-writing tells:

- em and en dashes (use commas, colons, parentheses, or two sentences),
- mirrored-contrast constructions ("not just X, it is Y"),
- hedging that says nothing ("arguably", "in many ways", "some might say"),
- false balance with no real other side ("on the other hand" as filler),
- generic openers ("in today's fast-paced world", "let's dive in"),
- empty intensifiers ("truly", "incredibly", "game-changing"),
- list bloat: bullets that restate each other,
- uniform sentence rhythm; vary length the way the voice guide's samples do.

Output:

- the polished draft: same message, same claims, same order,
- a change log: each edit alongside the tell it fixed,
- a before-and-after tell count, so the lift is visible.

Rules:

- Never add, soften, or strengthen a claim, number, or promise. If a
  sentence looks factually wrong, flag it for `content-qa` instead of
  fixing facts silently.
- Keep the quirks the voice guide endorses. The goal is the author's voice,
  not neutral text.
- Everything the author said stays intact. Only the machine tells go.
