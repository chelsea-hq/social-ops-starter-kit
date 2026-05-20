# Apify

Use Apify for public-data actor runs, creator/social intelligence, competitor
research, and dataset imports.

## Purpose In This Kit

- Pull public profile or post data for research.
- Run approved actors for TikTok, YouTube, X, Instagram, websites, or public
  competitor pages.
- Export dataset rows into `content/sources/` or campaign briefs.

## Env Vars

- `APIFY_API_TOKEN`: local token for approved actor runs.
- `REFERRAL_APIFY_URL`: optional resource or referral link.

## Safe Dry-Run Actions

- List the actor to use.
- Write the planned actor input.
- Estimate volume/cost.
- Define the dataset fields to import.
- Create a sample output mapping.

## Approval Required

- Paid actor runs.
- High-volume scraping.
- Recurring crawls.
- Imports into a CRM or contact list.
- Scraping anything private, restricted, or outside the brand owner's rights.

## Output Destinations

- `content/sources/`
- `content/briefs/`
- `content/by-type/seo-aeo-pages/`
- `content/by-type/ads/`
- `content/measured/`
