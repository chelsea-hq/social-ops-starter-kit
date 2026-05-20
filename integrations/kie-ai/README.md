# Kie.ai

Use Kie.ai as an optional paid media-generation provider for campaign visuals,
product shots, b-roll, video experiments, music/audio experiments, thumbnails,
and creative variants.

## Env Vars

- `KIE_AI_API_KEY`: local key for approved Kie.ai requests.
- `REFERRAL_KIE_AI_URL`: optional resource or referral link.

## Safe Dry-Run Actions

- List the intended model or media type.
- Estimate generation cost.
- Draft the prompt.
- Check brand rules from `brand/design.md`.
- Create a review packet before generation.

## Approval Required

- Any paid generation.
- Batch generation.
- Image-to-video or text-to-video experiments.
- Voice/music/audio generation.
- Use of private customer, founder, product, or client imagery.
- Publishing generated media.

## Output Destinations

- `content/renders/`
- `content/review/`
- `content/by-type/social-graphics/`
- `content/by-type/thumbnails/`
- `content/by-type/short-video/`
