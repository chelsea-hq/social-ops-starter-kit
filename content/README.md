# Content Folder

This folder is the working pipeline.

```text
inbox/       Raw files dropped in by the user
sources/     Normalized source records and transcripts
briefs/      Campaign briefs and asset briefs
drafts/      Generated copy, clip plans, captions, and asset specs
renders/     Images, videos, HTML previews, PDFs
review/      Approval packets and approval galleries
approved/    Human-approved assets only
scheduled/   Scheduler/export packages
published/   Live URLs and posting records
measured/    Performance notes and lessons
by-type/     Optional output-format library
```

## Rule

Only `approved/` should be eligible for external integrations.

Use `by-type/` to keep newsletters, blogs, carousels, social graphics, videos,
emails, lead magnets, ads, SEO/AEO pages, and automation packets easy to browse.
