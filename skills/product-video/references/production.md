# Local Product Video Production

This guide describes how an agent creates a campaign with tools already
available in the selected workspace. This skill does not bundle executable
renderers, a font, stock assets, or a sound-effects library.

## Check the chosen route

Inspect project instructions, manifests, and existing scripts before running a
command. Confirm paths and versions for the route actually needed:

| Route | Required tools | Result |
|---|---|---|
| Existing footage | ffmpeg; ffprobe for media inspection | Cut, captioned, reframed video |
| HTML animation | Node.js, importable Playwright, installed Chromium, ffmpeg | Agent-authored timeline rendered frame by frame |
| Existing Remotion project | Its configured Node runtime, dependencies, and compositions | Render through that project's verified command |
| Planning only | File-writing environment | Brief, storyboard, evidence ledger, review plan |

Check tools without installing anything, for example `ffmpeg -version` and
`ffprobe -version`. For a Node route, inspect `node --version`, installed
dependencies, and the configured browser path. Do not invoke an unverified
package runner that might fetch software. If anything is missing, explain the
specific requirement and wait for installation approval. Planning can continue.

No provider API key is needed for an entirely local workflow. Optional image,
voice, stock, or music services require their own readiness and approval steps.

## Authoring an HTML timeline

Build new composition code under the campaign's drafts folder. Use the brand's
approved assets and licensed fonts, or explicitly approved system-font
fallbacks. Keep assets local so a render does not unexpectedly fetch remote
images, scripts, or font files.

Use a single scene-data table with stable IDs, durations, content, and evidence
references. Derive scene offsets from that table; avoid separate hard-coded
timestamps for copy, animation, and audio that drift during revisions.

Make the composition expose:

- `window.videoReady`: resolves after required images, fonts, and diagrams load;
- `window.videoDuration`: the complete timeline length in seconds;
- `window.drawFrame(seconds)`: sets every visible state for that timestamp.

`drawFrame` must also work when called backward or repeatedly at the same time.
Use time-derived positions and opacity, not wall-clock timers or random motion.
An interactive preview may call it on animation frames, but export calls must
produce the requested timestamp independent of playback history.

Write a small campaign-local capture script that:

1. Opens only the approved local composition in a fresh browser context.
2. Blocks unapproved network requests and does not load a saved login profile.
3. Waits for `videoReady` and fails on missing assets or page errors.
4. Validates positive dimensions, frame rate, and a finite duration/range.
5. Calls `drawFrame(frameIndex / fps)` and saves numbered frames.
6. Checks all expected frames exist before invoking ffmpeg.
7. Uses process argument arrays rather than shell-interpolated paths.
8. Stops on a failed child process and closes the browser in a cleanup block.
9. Writes into a new revision folder; never overwrites approved media.

Serve the campaign folder only on loopback if a local HTTP server is needed.
Keep source folders narrow and stop the task's own server when finished.

## Previews

Before a full encode, capture the start, key reveal, and end of each scene plus
both sides of transitions. Inspect every requested aspect ratio independently.
Do not use a landscape approval as evidence that portrait is ready.

Check font loading, exact brand colors, text contrast and wrapping, logo
proportions, source labels, and UI controls. Recheck after any layout or timing
change. Keep the image paths and review findings in the checkpoint.

## Encoding

Use numbered local frames or the approved footage as input. A typical delivery
choice is an MP4 with H.264 video, yuv420p pixels, and AAC audio when present;
verify the destination's requirements if a different format is requested.

The following is a command shape for an existing numbered-frame directory, not
a provided renderer. Replace every example path after verifying the actual
files. `-n` prevents accidental replacement:

```bash
ffmpeg -n -framerate 30 -i frames/frame-%06d.png \
  -c:v libx264 -pix_fmt yuv420p -movflags +faststart silent-master.mp4
```

Keep dimensions even for this pixel format. Set the frame rate explicitly and
verify encoded duration against the approved timeline. Preserve the silent
master when making audio variants.

## Audio and short versions

Record the source and usage permission for music and effects. Use supplied
tracks, approved asset libraries, or separately authored synthesis when that
work was requested. This skill includes no automatic track selection or sound
synthesis commands.

Plan cues in the storyboard. Synchronize clicks with visible, already-present
controls and match their effects to the real UI. Listen for clipped peaks,
abrupt endings, obscured effects, and music that makes captions harder to follow.
Measure the final encoded mix if a loudness target is part of the brief.

Prefer re-rendering selected scene ranges for short versions of an animated
composition. For footage, use accurate trims and re-encode as needed. Check
cut boundaries, preserve qualifiers and demo labels, and leave enough CTA
reading time. A new aspect ratio requires layout/crop review, not just resizing.

## Verify the delivered file

Inspect metadata with the installed probe tool. For example:

```bash
ffprobe -v error -show_entries \
  format=duration:stream=codec_name,codec_type,width,height,r_frame_rate,pix_fmt \
  -of json silent-master.mp4
```

Extract stills from the encoded MP4, not only from the composition. Watch the
whole export at normal speed and listen to audio versions. Record the actual
dimensions, duration, codecs, tested player, and any unperformed checks.

## Kit handoff

When used inside the full kit, follow its existing motion, ffmpeg, and approval
skills for the chosen route. Run the gallery helper only after inspecting its
arguments and manifest format. Do not invent a command based on its name.

Portable installs may not include the full kit's guides or gallery tooling.
The bundled brief, story, and production guides remain usable on their own;
deliver a Markdown packet with local artifact links if no gallery helper exists.
