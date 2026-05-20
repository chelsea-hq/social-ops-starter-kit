# Provenance And IP Safety

Use this before making a customized version public, especially if workflows,
frameworks, templates, or notes were adapted from Obsidian, courses, client
work, communities, books, agencies, or paid resources.

This is a practical safety checklist, not legal advice.

## Public Release Rule

Only ship material that is one of these:

- original to this starter kit,
- generic operating structure,
- publicly documented facts or provider names,
- fictional sample material,
- material you have explicit permission to share,
- short references to outside tools or concepts with attribution when useful.

Do not ship:

- paid course frameworks copied closely,
- private client workflows copied directly,
- transcripts, vault notes, CRM records, or internal docs,
- proprietary naming from another operator's system,
- distinctive diagrams, phrases, formulas, or examples from someone else's work,
- screenshots from private tools or accounts,
- claims, case studies, or proof you cannot verify.

## Framework Safety Test

For every framework, ask:

1. Is this mostly a generic process anyone could describe?
2. Did we rename and restructure it around our own operating system?
3. Are there distinctive phrases or step names from a specific creator?
4. Is the example fictional or approved?
5. Would I be comfortable saying where this came from in public?

If the answer to 3 is yes or 5 is no, rewrite it as a generic pattern or remove
it from the public kit.

## SEO / AEO / GEO Notes

The kit can include SEO, AEO, and GEO workflows as generic operating patterns.
Keep them focused on:

- user questions,
- source-backed answers,
- comparison criteria,
- FAQ and schema opportunities,
- citation/proof readiness,
- repurposing winners into durable pages.

Avoid packaging someone else's branded SEO/GEO system, named formula, course
worksheet, private checklist, or proprietary terminology.

## Obsidian-To-Public Rewrite Rule

If something came from an Obsidian note:

1. Remove private people, client, project, and account references.
2. Remove exact copied language from courses, books, newsletters, or paid
   resources.
3. Convert private examples into fictional examples.
4. Convert distinctive frameworks into generic operating patterns.
5. Add a provenance note if a public source should be credited.

## Attribution

Provider names such as Google Drive, Canva, OpenAI, Anthropic, Hyperframes,
GHL, ManyChat, Remotion, and ffmpeg can be mentioned as integration targets.
Do not imply endorsement, partnership, or official certification unless it is
true.

For public sources, prefer a short note like:

```text
Inspired by public best practices for answer-first SEO and content operations;
adapted into an original approval-first workflow.
```

## Before Publishing

Run:

```bash
python3 scripts/scan_sensitive.py .
python3 scripts/release_audit.py
```

Then manually review:

- `obsidian/`
- `patterns/`
- `playbooks/`
- `templates/`
- `skills/`
- `brands/example-brand/`
- `content/briefs/`
- `content/drafts/`

The scripts catch obvious issues. Human judgment catches provenance and
copyright risk.
