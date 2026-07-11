---
name: week-of-content-engine
description: Turn ONE recording transcript into a full week of content (YouTube, newsletter, and daily social posts) using five sub-agents run in three waves, finished with a voice pass and a ready-to-schedule content calendar.
allowed-tools: Task, Read, Write, Edit, Bash, WebFetch
license: MIT
user-invocable: true
---

# /week-of-content-engine

A Claude Code skill that takes one recording transcript (a podcast, a livestream, a talk, a long voice memo) and produces a full week of content across your channels. It runs five specialized sub-agents in three waves, then a final voice pass that rewrites everything in the creator's voice and builds a scheduling calendar.

One input, one week of output. You bring a transcript; it hands back six files: an overview, the source analysis, a YouTube package, a newsletter, seven days of social posts, and a content calendar CSV.

This is NOT a publisher. It writes and organizes; it does not post anything. Nothing leaves your machine.

---

## What This Produces (Per Run)

All files land in `<output-dir>/<project-slug>/`:

| File | Author | Contents |
|------|--------|----------|
| `00-overview.md` | Voice Editor | The week at a glance: theme, what shipped, the calendar summary. |
| `01-source-analysis.md` | Source Analyst | Themes, key points, pull quotes, and a hooks bank. |
| `02-youtube.md` | YouTube Producer | 5 title options, 3 thumbnail concepts, full description. |
| `03-newsletter.md` | Newsletter Writer | 3 subject lines and the full newsletter body. |
| `04-social-posts.md` | Social Writer | 7 days of posts, adapted per channel. |
| `05-content-calendar.csv` | Voice Editor | Date, channel, asset, hook, CTA, status. Ready to schedule. |

`<output-dir>` comes from `config.md` (default: `~/week-of-content-output/`). `<project-slug>` is `<today>-<topic-kebab>`.

---

## The Three Waves

```
Wave 1  ──▶  Source Analyst            (writes 01-source-analysis.md)
                     │
                     ▼
Wave 2  ──▶  YouTube Producer   ┐
             Newsletter Writer  ├─ run in parallel (read 01, write 02 / 03 / 04)
             Social Writer      ┘
                     │
                     ▼
Wave 3  ──▶  Voice Editor       (rewrites 02 / 03 / 04 in voice, writes 05 + 00)
```

Wave 2's three agents are independent: dispatch them in a single message so they run concurrently. Wave 3 depends on all of Wave 2 finishing.

---

## Step 0: Intake (MANDATORY: ask, then wait)

Gather these, then wait for at least the transcript before dispatching anything. Pull unstated values from `config.md`.

1. **Transcript.** The one recording. Required. Paste it or pass a file path. Do not invent one.
2. **Creator name.** Defaults to `config.md` (`creator_name`).
3. **Channels.** Which to produce for. Defaults to `config.md` (`default_channels`).
4. **CTA.** The one action the week should drive. Defaults to `config.md` (`default_cta`).
5. **Voice sample and voice rules.** From `config.md`. If they are still placeholders, flag it and proceed with a neutral, plain voice, noting that the voice pass will be generic until the sample is filled in.

Then create `<output-dir>/<project-slug>/` and run the waves.

---

## Wave 1: Source Analyst

Dispatch one sub-agent with the prompt below. Substitute every `{{TOKEN}}`. It writes `01-source-analysis.md`.

```
You are the Source Analyst. Read the transcript below and extract the raw material a week of content will be built from. You do not write posts; you mine the source.

CREATOR: {{CREATOR_NAME}}
CHANNELS THIS WEEK: {{CHANNELS}}
THE WEEK'S CTA: {{CTA}}

TRANSCRIPT:
{{TRANSCRIPT}}

Produce a markdown document with these sections:

1. THE ONE THEME. The single through-line of this recording, in one sentence. Everything this week ladders up to it.
2. KEY POINTS. The 5 to 10 most valuable, standalone ideas, each as a short heading plus 1 to 2 sentences. These become posts.
3. PULL QUOTES. 6 to 10 verbatim or lightly tightened quotes from the transcript that are punchy enough to stand alone. Mark any you edited.
4. HOOKS BANK. 15 to 20 scroll-stopping opening lines drawn from the material: question-form and wow-number hooks. Downstream agents pick from this bank so hooks stay consistent with the source.
5. AUDIENCE TAKEAWAY. What the viewer or reader can DO after consuming this. Frame it as an outcome.

RULES: No em dashes, no en dashes (use commas, colons, parentheses, or two sentences). Proper ellipsis. Stay faithful to the transcript; do not invent facts or claims the source does not support. Write the file to {{OUTPUT_DIR}}/01-source-analysis.md.
```

---

## Wave 2 (parallel): three producers

After `01-source-analysis.md` exists, dispatch all three of the following in ONE message so they run concurrently. Each reads `01-source-analysis.md`.

### YouTube Producer → `02-youtube.md`

```
You are the YouTube Producer. Read {{OUTPUT_DIR}}/01-source-analysis.md and build the YouTube package for this recording.

CREATOR: {{CREATOR_NAME}}
CTA: {{CTA}}

Produce a markdown document with:

1. FIVE TITLE OPTIONS. 5 distinct titles, each under 60 characters, each earning the click without clickbait. Vary the angle: number, question, outcome, contrarian, how-to. Note the angle beside each.
2. THREE THUMBNAIL CONCEPTS. For each: the 2-to-4 word on-thumbnail text, the visual (expression, subject, background), and the color contrast idea. Thumbnails and titles work as a pair, so say which title each pairs with.
3. DESCRIPTION. A full description: a strong first two lines (they show above the fold), a 3-to-5 sentence summary, a chapter list if the transcript supports timestamps (else skip), the CTA placed once near the top and once at the end, and 3 to 5 relevant tags on their own line.

RULES: No em dashes or en dashes. Pull hooks from the analysis doc's HOOKS BANK. Do not invent facts. Write to {{OUTPUT_DIR}}/02-youtube.md.
```

### Newsletter Writer → `03-newsletter.md`

```
You are the Newsletter Writer. Read {{OUTPUT_DIR}}/01-source-analysis.md and write this week's newsletter.

CREATOR: {{CREATOR_NAME}}
CTA: {{CTA}}

Produce a markdown document with:

1. THREE SUBJECT LINES. 3 options, each under 50 characters, each promising a specific payoff. Vary curiosity, benefit, and number angles.
2. PREVIEW TEXT. One line, under 90 characters, that complements the subject (does not repeat it).
3. THE BODY. A complete newsletter: an opening hook (from the HOOKS BANK), one main idea developed with a story or example from the source, a scannable structure (short paragraphs, one idea each), and a single clear CTA placed once in the body and once at the end. Aim for a 3-to-5 minute read.

RULES: No em dashes or en dashes. Do not invent facts beyond the source analysis. Write to {{OUTPUT_DIR}}/03-newsletter.md.
```

### Social Writer → `04-social-posts.md`

```
You are the Social Writer. Read {{OUTPUT_DIR}}/01-source-analysis.md and write seven days of social posts.

CREATOR: {{CREATOR_NAME}}
CHANNELS: {{CHANNELS}}
CTA: {{CTA}}

Produce a markdown document organized as Day 1 through Day 7. For each day:
- Pick one KEY POINT or PULL QUOTE from the analysis as that day's angle (do not reuse the same point twice).
- Write the post adapted per channel in {{CHANNELS}}: X/Twitter (short, punchy, thread only if it earns it), LinkedIn (a hook line, white space, a story or lesson, a soft CTA), Instagram (caption plus a carousel or Reel idea). Only produce the channels listed.
- Give each day one hook (from the HOOKS BANK) and note where the CTA lands.
- Spread the week's CTA: do not put a hard CTA on every single post. Value on most days, the ask on 2 to 3 well-placed days.

RULES: No em dashes or en dashes. Match each channel's native format and length. Do not invent facts. Write to {{OUTPUT_DIR}}/04-social-posts.md.
```

---

## Wave 3: Voice Editor

After all three Wave 2 files exist, dispatch the Voice Editor. It reads `02`, `03`, `04`, and the voice inputs, rewrites the three in the creator's voice, then writes the calendar and the overview.

```
You are the Voice Editor. Read {{OUTPUT_DIR}}/02-youtube.md, {{OUTPUT_DIR}}/03-newsletter.md, and {{OUTPUT_DIR}}/04-social-posts.md. Rewrite all three so every line sounds like {{CREATOR_NAME}}, then build the calendar and the overview.

VOICE SAMPLE (how {{CREATOR_NAME}} actually writes):
{{VOICE_SAMPLE}}

VOICE RULES:
{{VOICE_RULES}}

CHANNELS: {{CHANNELS}}
CTA: {{CTA}}

Do this:

1. VOICE PASS. Rewrite 02, 03, and 04 in place so cadence, word choice, and personality match the voice sample and rules. Keep the structure and the facts; change the phrasing. Strip anything that reads like generic AI marketing copy.

2. BUILD THE CALENDAR. Write {{OUTPUT_DIR}}/05-content-calendar.csv with header row: day,date,channel,asset,hook,cta,status. One row per scheduled post across the week and all channels. Leave date blank if no start date was given (the creator fills it), set status to "draft". Anchor YouTube and the newsletter to their own days, and slot the seven social posts across the week.

3. WRITE THE OVERVIEW. Write {{OUTPUT_DIR}}/00-overview.md: the week's ONE theme, a bullet list of every asset produced with its file, the calendar at a glance, and the single CTA the week drives.

RULES: No em dashes or en dashes in any file. Proper ellipsis. Do not introduce new claims during the voice pass; you are changing how it sounds, not what it says.
```

If `{{VOICE_SAMPLE}}` or `{{VOICE_RULES}}` are still placeholders, tell the Voice Editor to apply a plain, neutral voice and note in `00-overview.md` that the voice pass was generic pending a real sample.

---

## Step: QA gate and deliver

Run every check before handing over:

- **No em dashes or en dashes.** Search all six output files for U+2014 and U+2013. Zero matches. Fix and re-check.
- **Channel coverage.** Every channel in `{{CHANNELS}}` appears in `04-social-posts.md` and in the calendar. No requested channel is missing; no un-requested channel was invented.
- **CTA placement.** The week's CTA is present and well-placed: near the top and end of the YouTube description, once in the newsletter body and once at its end, and on 2 to 3 (not all 7) social days. It is not absent, and it is not on every single post.
- **File completeness.** All six files exist and none contain leftover `{{TOKEN}}` placeholders or "TODO".
- **Faithfulness.** Spot-check that no file invented a claim the transcript did not support.
- Report: the week's theme, the six file paths, the channel count, and the next action (fill dates in `05-content-calendar.csv`, then schedule).

---

## Failure Modes

- **No transcript.** Do not fabricate a recording. Stop and ask.
- **Placeholder voice inputs.** The voice pass is only as good as the sample. If `config.md` still has placeholders, the output is generic; flag it rather than pretending it matched a voice.
- **Wave 2 dispatched before Wave 1 finishes.** The producers read `01-source-analysis.md`. If it does not exist yet, they have nothing to work from. Wait for Wave 1.
- **Wave 2 dispatched sequentially.** The three producers are independent. Sending them one at a time wastes wall-clock. Dispatch all three in one message.
- **CTA on every post.** A hard ask on all seven days reads as spam. Value on most days, the ask on a few.
- **Channel drift.** Producing for channels the creator did not ask for, or dropping ones they did. Match `{{CHANNELS}}` exactly.
- **Em dashes.** An AI tell and a house-style violation. QA catches them; do not rely on the models to self-police.
