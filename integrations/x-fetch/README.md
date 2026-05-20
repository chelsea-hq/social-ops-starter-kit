# X / Thread Fetching

Use this for public X/Twitter links that should become source material for a
brief, reaction, script, resource page, or research packet.

## Env Vars

- `ADHX_API_BASE`: optional public-read endpoint base for X post fetching.
- `X_BEARER_TOKEN`: optional official API token if the brand has one.

## Safe Actions

- Fetch public post/thread JSON.
- Summarize the source.
- Extract hooks, claims, media links, and comments worth reviewing.
- Combine with transcript providers when the post has video.

## Rules

- Public sources only.
- Do not fetch protected/private accounts.
- Do not post, like, reply, or DM from this lane.
- Treat fetched media URLs as temporary; save source notes, not private copies,
  unless the owner has permission.
