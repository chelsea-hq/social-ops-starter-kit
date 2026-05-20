# Release Checklist

Use this before turning the starter kit into a public GitHub repo, GitHub
template repo, shared zip, Codex skill pack, or Claude Code starter.

## Required Before Public Sharing

- [ ] Choose a license intentionally.
- [ ] Run `python3 scripts/scan_sensitive.py .`.
- [ ] Run `python3 scripts/release_audit.py`.
- [ ] Run `python3 scripts/smoke_test.py`.
- [ ] Review `PROVENANCE_AND_IP.md` for any Obsidian, SEO, AEO, GEO, course, or
      borrowed-framework material.
- [ ] Review `.sensitive-terms` locally if this kit touched private work.
- [ ] Confirm `.env` and provider credentials are not present.
- [ ] Confirm `content/inbox/` contains no private raw material.
- [ ] Confirm `content/renders/` and `content/review/assets/` do not contain
      private generated outputs.
- [ ] Confirm all examples are fictional or explicitly approved.
- [ ] Confirm `brands/example-brand/` is the only filled public sample brand.
- [ ] Confirm integration docs are dry-run first.
- [ ] Confirm the Google Drive process requires approval before upload.
- [ ] Confirm `REPURPOSING_PIPELINE.md` and
      `templates/video-repurpose-render-spec.md` are included if sharing the
      video repurposing skill bundle.
- [ ] Confirm no paid-course, private-community, client, or copied framework
      language is being relicensed under MIT.

## GitHub Repo Setup

1. Initialize git from this folder.
2. Run the sensitive scan.
3. Review `git status --short`.
4. Make a clean first commit.
5. Decide whether the repo should be private, public, or a template repo.
6. Add a real license before making it public.
7. Create a release zip only from committed files.

## GitHub Template Repo

Choose this when friends should clone or generate their own copy.

- Keep root `brand/` blank.
- Keep `brands/example-brand/` fictional.
- Keep `.env.example` blank.
- Keep generated renders out of the repo.
- Use issues or docs for requested adapters instead of enabling live actions.

## Codex Or Claude Skill Pack

Choose this when the value is mostly reusable agent behavior.

- Start with the compact skill set in `SKILL_PACK.md`.
- Bundle only the supporting docs each skill references.
- Keep client-specific brand files outside the shared pack.
- Test the skill pack against `brands/example-brand/`.

## Both

Choose both when you want:

- a template repo for full content operations,
- portable skills for adding the same workflows to other repos,
- one fictional demo brand that proves the loop end to end.
