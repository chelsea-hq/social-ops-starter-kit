---
name: social-approval-operator
description: Package drafts for human review and block live actions until approved.
argument-hint: "[draft path]"
---

# Social Approval Operator

Create a review packet for a draft or campaign.

Include:

- source summary,
- audience,
- goal,
- draft assets,
- CTA,
- claims to verify,
- exact action requested,
- approval status,
- next step.

Never publish, schedule, send, DM, email, or mutate a CRM from this skill.

If the asset is visual or video, call the approval gallery flow:

```bash
python scripts/build_approval_gallery.py --brand "[Brand]" --title "[Batch]"
```

Then ask the human to open `content/review/index.html` and export the review
summary.
