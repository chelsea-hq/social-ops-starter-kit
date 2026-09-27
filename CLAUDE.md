# Claude Code Project Memory

This project is a portable social/content operations starter kit.

## North Star

Turn messy raw input into approved, platform-native content packages with
brand memory, source status, approval gates, and reusable learning.

## First Run ("Set me up")

If the user says "Set me up" or asks for content while `brand/brand-profile.md`
is still the unfilled template, the first job is onboarding, in this order:

1. Ask if they already have brand or design material: a design file another
   AI made (Claude, Codex, v0, Lovable), a brand kit PDF, a style guide, or a
   website that already looks right. Import it per
   `skills/brand-kit-builder/SKILL.md` before asking any interview question.
   Having nothing is a completely normal answer: skip straight to the
   interview and build a first-pass brand from it (see ONBOARDING.md "If
   They Do Not Have Brand Assets"), marking invented visuals provisional.
2. Run `skills/brand-kit-builder/SKILL.md` as an interview for whatever the
   imported material did not answer (plain language, one question group at a
   time) and fill the `brand/` files.
3. Tell the user exactly where to drop assets: logos in `brand/assets/logos/`,
   headshots in `brand/assets/photos/founder/`, product shots in
   `brand/assets/photos/product/`, fonts in `brand/assets/fonts/`.
4. Show the visual payoff: run
   `python3 scripts/render_brand_graphics.py --open` and include the review
   file link printed by the command. They should see sample graphics in their own
   colors within the first ten minutes.
5. Ask which tools they already use, by name: Metricool, GoHighLevel,
   Zernio (or Late), Beehiiv, Resend, ManyChat, anything else from
   `ENVIRONMENT.md`. For each one they use:
   - copy `.env.example` to `.env` if it does not exist,
   - walk them to the key in plain language (see "Connect The Tools You
     Already Use" in `ONBOARDING.md` for where each key lives),
   - have them paste it into `.env` themselves; never ask them to paste a
     key into the chat, and never print key values,
   - run `python3 scripts/doctor.py` and confirm the tool shows as
     configured.
   Tools they do not use get skipped without comment. Zero keys is a fully
   working setup; keys only add draft-mode handoffs, and nothing goes live
   without approval either way.

Refuse to generate brand content before the brand profile exists. Generate a
short "what to do next" checklist instead.

## Working Mode

Use the repo files as the source of truth:

- `ONBOARDING.md` for first setup
- `brand/design.md` for visual identity
- `brand/` for voice, positioning, offers, and audience
- `brands/` for multi-brand mode
- `content/` for work in progress
- `obsidian/` for note templates
- `playbooks/` for workflow rules
- `skills/` for reusable agent behavior

If the user has multiple brands, ask which brand is active and load only that
brand's files before creating content.

When unsure, create a draft and mark it `needs_review`. Do not assume approval.

## Human Gates

The human must approve:

- final copy,
- final visuals,
- live posts,
- scheduled posts,
- YouTube/video downloads,
- platform media uploads,
- DMs,
- email sends,
- CRM mutations,
- website production publishes,
- account login or MFA steps.

## Output Style

Prefer practical, specific content. Avoid generic AI marketing language,
corporate filler, fake urgency, and unsupported claims.

Use commas, colons, parentheses, or separate sentences instead of em or en
dashes. Run `voice-polish` and `content-qa` before review, including captions,
scripts, and on-screen text. Flag quoted-source conflicts without rewriting
source material silently.

After making or revising assets, use `approval-gallery-builder` to build and
open the active brand's batch with `--open` before requesting approval. Include
written drafts as well as media, captions, and source context. Provide the actual
file link. If browser opening is blocked, report it without bypassing the policy.
See `playbooks/approval-gallery.md` for the manifest and review receipt contract.
