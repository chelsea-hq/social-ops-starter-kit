# Marketing Skills Inspiration

Use this note when deciding what to add next from public marketing, agent, and
video-tooling repos.

The rule: adapt patterns, do not vendor prompt text. If a future workflow
closely follows another repo, first review its license, preserve attribution,
and log the decision in `templates/provenance-log.md`.

The current templates added from this review are original Marketing Hub scaffolds.
The repos below are listed as public inspiration and optional companion tools,
not bundled source material.

## Repos Reviewed

| Repo | Useful pattern | Starter kit decision |
| --- | --- | --- |
| https://github.com/coreyhaines31/marketingskills | Broad marketing skill library covering product marketing, SEO, content, CRO, ads, lifecycle, launch, and sales enablement. | Add original templates for marketing context, AI visibility, and content scoring. Link as an optional companion instead of reusing its instructions. |
| https://github.com/charlie947/social-media-skills | Practical social workflows such as content matrices, hooks, profile optimization, post scoring, reels, and thumbnails. | Add a native post scorecard and content-matrix workflow that uses this kit's brand, source, proof, and approval files. |
| https://github.com/google-labs-code/design.md | Structured visual identity file for agents. | Keep `brand/design.md` as the first onboarding file and make it more central to every creative workflow. |
| https://github.com/VoltAgent/awesome-design-md | Examples of agent-readable design files. | Use as reference when improving design examples, not as bundled content. |
| https://github.com/heygen-com/hyperframes | HTML-driven video rendering workflow. | Keep Hyperframes as an optional richer motion lane for finished assets. |
| https://github.com/browser-use/video-use | Video editing with coding agents. | Treat as optional advanced video tooling after the core repurposing spec is filled. |
| https://github.com/rendi-api/ffmpeg-cheatsheet | ffmpeg command reference. | Keep `rendering/ffmpeg.md` focused on approved commands and QA checks. |
| https://github.com/mvanhorn/last30days-skill | Recent social/web research skill with shareable briefs. | Add a trend-research intake pattern later, with clear source/citation rules and no scraping without approval. |
| https://github.com/safishamsi/graphify | Turns folders and docs into a queryable knowledge graph. | Consider later for teams with lots of source material, transcripts, and proof assets. |
| https://github.com/promptfoo/promptfoo | Prompt and agent testing in CI. | Consider later for testing content QA prompts, claim checks, and risky live-action workflows. |
| https://github.com/automazeio/ccpm | GitHub Issues and worktrees for parallel agent work. | Consider later for an agency/team operating mode, not required for friends on day one. |
| https://github.com/nateherkai/AIS-OS | Simple recurring setup and review rhythm for an AI operating system. | Use a generic recurring review cadence as inspiration, but keep this kit centered on content operations and approvals. |

## Best Ideas To Add

1. Canonical marketing context.

   The kit already has `brand/brand-profile.md`, `brand/design.md`, and
   `brand/voice-guide.md`. A marketing context file should connect those files
   to audience, positioning, competitors, objections, customer language, proof,
   offers, and channel goals so every skill starts from the same operating
   truth.

2. AI visibility audit.

   The current SEO/AEO template is useful but light. Add a fuller audit that
   tracks target queries, answer engines, current citation visibility,
   competitor citations, answer blocks, third-party mentions, robots/indexing
   checks, schema opportunities, and source-backed claims.

3. Post scorecard.

   Friends need a quick way to decide whether a post is ready to review,
   revise, or reject. The scorecard should use their own performance data when
   available, but fall back to brand/source/approval checks without scraping or
   live integrations.

4. Content matrix.

   A simple matrix helps convert content pillars into platform-native ideas.
   It should avoid generic idea lists and require each idea to specify source,
   audience, proof, CTA, platform, and approval state.

5. Trend and customer-language intake.

   Add a pattern for collecting recent market signals from approved sources:
   sales notes, comments, Reddit, YouTube, search results, newsletters, support
   tickets, and community posts. Every external quote or claim should include a
   source link and capture date.

6. Evaluation and regression checks.

   A future version can test whether skills keep honoring brand voice, proof
   requirements, dry-run defaults, and approval gates. This is where prompt
   testing tools become useful.

7. Team mode.

   A later version can add GitHub Issue templates, owners, review queues, and
   weekly audits for teams running multiple campaigns or brands.

8. Disciplined marketing loops.

   Repeating work needs a real signal, realistic cadence, self-check, stored
   state, deduplication, cooldown, stop conditions, and an approval boundary.
   The kit now provides an original local contract in
   `skills/marketing-loop-operator/` and `templates/marketing-loop.md` instead
   of bundling external loop instructions.

## Near-Term Implementation

Add these first because they make the kit more powerful without requiring new
accounts, keys, or live actions:

- `templates/marketing-context.md`
- `templates/ai-visibility-audit.md`
- `templates/post-scorecard.md`
- `templates/content-matrix.md`
- `templates/marketing-loop.md`

Then update the onboarding docs so a new user understands that the flow is:

```text
brand/design.md
-> brand/brand-profile.md
-> brand/voice-guide.md
-> templates/marketing-context.md
-> campaign brief
-> draft pack
-> scorecard / QA
-> approval gallery
-> approved assets
```

## Do Not Add Yet

- Live scraping as a default step.
- Paid APIs or browser-session workflows as a required path.
- Exact skill instructions lifted out of public repos.
- Named frameworks from courses, creators, or communities unless attribution and
  license review are complete.
- Claimed benchmarks or statistics without source links and dates.
