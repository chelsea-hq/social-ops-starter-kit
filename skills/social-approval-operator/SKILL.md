---
name: social-approval-operator
description: Package drafts for human review and block live actions until approved.
argument-hint: "[draft path]"
---

# Social Approval Operator

Create a review packet for a draft or campaign. Include the active brand, source
summary, audience, goal, draft assets, CTA, claims to verify, exact action
requested, approval status, and next step.

Run `voice-polish` and `content-qa` on every generated caption, script, headline,
blog, and newsletter. Use no em or en dashes. Check visible text inside media.

Use `approval-gallery-builder` for both written drafts and media. Include all
files and accompanying copy in the active brand's batch, then build and open it:

```bash
python3 scripts/build_approval_gallery.py --brand "[Brand]" --title "[Batch]" --open
```

Use a separate named manifest and output when other campaigns are present.
Provide the actual review-page link and ask the human to review each asset,
leave notes, and use **Save review**. Verify returned decisions against the
current brand, batch, paths, and revisions before applying them. If opening was
blocked, report that fact and provide the file link without a policy workaround.

Never publish, schedule, send, DM, email, or mutate a CRM from this skill.
