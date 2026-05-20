# Integration Safety Pattern

Integrations are useful only when they are boring, explicit, and reversible.

## Default Mode

Every integration starts as dry-run. The agent writes a package describing the
action instead of taking the action.

## Approved Action Package

Include:

- provider,
- account or workspace label,
- action type,
- target object,
- payload preview,
- required secrets,
- risk level,
- rollback note,
- human approval record.

## Live Action Boundary

Require separate approval before:

- running paid Apify actors,
- generating paid media with Kie.ai, Gemini, Hyperframes, or similar providers,
- running fal.ai, Runway, HeyGen, Suno, Canva, Gamma, Adobe, or stock-media
  batches that spend credits or export production assets,
- running transcription batches,
- posting or scheduling,
- sending email,
- sending DMs,
- updating CRM contacts,
- adding tags,
- uploading or replacing Drive files,
- activating automations,
- changing workflow logic.

## Referral Links

Referral or affiliate links are allowed only when:

- the owner approves them,
- the link is relevant,
- the disclosure is clear,
- a non-referral alternative can be documented when appropriate.
