# The Hub (Visual Dashboard)

A local-first dashboard over this kit. It reads the kit's own folders and shows
your marketing operation visually: setup progress, brand assets, the content
pipeline, and which tools are connected.

No accounts, no database, no hosting. It runs on your machine and never sends
anything anywhere.

## Run It

```bash
cd hub
npm install
npm run dev
```

Then open http://localhost:8799

## What Each Page Shows

- **Overview**: a setup checklist computed live from your files, plus pipeline
  counts. Finish the checklist and you are fully onboarded.
- **Brand & Assets**: upload slots for logos, headshots, product photos,
  screenshots, fonts, colors, video, and examples. Files land in
  `brand/assets/`, exactly where your agent looks for them.
- **Pipeline**: the `content/` folders as a board, inbox through published.
- **Connectors**: every optional provider, whether its key is present in
  `.env`, and what connecting it unlocks. Key values never leave your machine
  and are never displayed.

## The Theme Follows Your Brand

The hub starts neutral. When you add hex colors to `brand/design.md` and drop a
logo into `brand/assets/logos/`, the dashboard recolors itself and shows your
logo. That is the fastest way to feel the kit "become yours."

## Safety

- The hub reads `.env` only to check whether keys are present (true/false).
- Dry-run status is shown in the sidebar at all times.
- Do not deploy the hub to a public URL as-is; it is built to run locally
  against your own files.
