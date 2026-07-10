# Repurposing Pipeline

This is the full longform-to-finished-assets lane for videos, podcasts,
webinars, interviews, demos, calls, and source-heavy expert content.

Everything starts dry-run. Finished assets still need human approval before they
are uploaded, scheduled, posted, emailed, or connected to a CRM.

## Required Brand Inputs

Before rendering finished clips, the active brand should define:

- logo paths in `brand/design.md` or `brands/<slug>/design.md`,
- caption/subtitle style,
- fonts and colors,
- lower-third style,
- intro and outro asset paths, or a note that they are missing,
- watermark placement,
- CTA style,
- thumbnail/title-card rules,
- safe margins for Reels, TikTok, Shorts, LinkedIn, and YouTube.

Recommended asset locations:

```text
brand/assets/logos/
brand/assets/video/intro.mp4
brand/assets/video/outro.mp4
brand/assets/video/b-roll/
brand/assets/screenshots/
```

For multi-brand mode, use the same structure under:

```text
brands/<brand-slug>/assets/
```

## Pipeline

1. Source intake  
   Put raw video, audio, transcript, or source notes in `content/inbox/`.

2. Source record  
   Normalize the source into `content/sources/` with source status, private
   exclusions, transcript status, and usage rights.

   For YouTube or longform-to-shortform packages, use:

   ```bash
   python3 scripts/create_shortform_package.py \
     --brand <brand-slug> \
     --title "<source title>" \
     --source-url "<youtube-or-video-url>"
   ```

3. Clip selection  
   Identify candidate moments by timecode. Save clip decisions in
   `content/drafts/<source>/clips.json` or a Markdown clip table.

4. Platform copy  
   Write hooks, captions, titles, descriptions, CTAs, and claims-to-verify for
   each platform.

5. Render spec  
   Create a render spec from `templates/video-repurpose-render-spec.md`. This is
   where intro, outro, logo, captions, lower thirds, aspect ratios, b-roll,
   thumbnails, export naming, and delivery destinations are made explicit.

6. Production lane  
   Choose the smallest lane that can produce the asset:

   - ffmpeg for cuts, crops, captions, intro/outro stitching, watermarks, and
     deterministic formatting.
   - Remotion for repeatable branded templates, animated captions, title cards,
     lower thirds, and programmable layouts.
   - Hyperframes-compatible motion for richer agent-assisted video editing,
     branded motion systems, campaign videos, and educational clips.
   - HTML graphics for carousels, thumbnails, static title cards, PDFs, and
     approval previews.

7. Draft renders  
   Save generated files under `content/renders/<source>/`. Keep raw cuts and
   formatted exports separate.

8. Review packet  
   Build a review packet or approval gallery in `content/review/`. Include the
   source summary, clip table, captions, visual specs, claims to verify, and
   approval status.

9. Approved assets  
   Move only approved files and copy into `content/approved/<campaign>/`.

10. Delivery  
   Export manually or create a Drive manifest from
   `templates/drive-export-manifest.md`. Uploading to Google Drive still needs
   explicit approval.

11. Measurement  
   Record live URLs, platform, date, post copy, asset version, and notes in
   `content/published/` and `content/measured/`.

## Output Checklist

Every finished repurposing packet should include:

- active brand,
- source summary,
- source status,
- transcript status,
- private/excluded sections,
- clip candidates,
- final selected clips,
- platform-specific captions,
- caption/subtitle file or style,
- title-card or thumbnail direction,
- intro/outro decision,
- logo/watermark decision,
- lower-third decision,
- aspect-ratio exports,
- approval status,
- next action,
- optional Drive export manifest.

## Approval Gates

Get explicit approval before:

- downloading or processing third-party videos,
- using private source footage externally,
- generating paid media,
- rendering batches through Hyperframes or another paid provider,
- uploading to Drive,
- scheduling or publishing,
- sending emails or DMs,
- mutating GHL, ManyChat, or another CRM/funnel tool.
