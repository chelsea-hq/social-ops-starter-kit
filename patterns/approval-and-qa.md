# Approval And QA Pattern

Approval is a product feature, not an afterthought.

## Approval States

- `draft`: agent-created, not ready for review.
- `review`: ready for human decision.
- `approved`: can move to export or scheduling.
- `revise`: needs changes before approval.
- `rejected`: do not use.
- `published`: live externally.

## Every Review Packet Needs

- asset ID,
- platform,
- preview,
- source status,
- claims to verify,
- visual notes,
- CTA,
- decision field,
- reviewer notes.

## QA Checklist

- No secrets or private client data.
- Brand and voice match the active brand.
- Claims are source-backed or marked for verification.
- Links, dates, names, and screenshots are checked.
- Captions are readable on mobile.
- Platform copy is not duplicated everywhere.
- Referral/resource links are disclosed when used.
- Integration actions remain dry-run until separately approved.
