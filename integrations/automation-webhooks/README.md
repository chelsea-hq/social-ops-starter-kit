# Automation Webhooks

Use n8n, Make, Zapier, or custom webhooks as optional bridges after content is
approved.

## Env Vars

- `N8N_WEBHOOK_URL`
- `MAKE_WEBHOOK_URL`
- `ZAPIER_WEBHOOK_URL`
- `CUSTOM_WEBHOOK_URL`

## Safe Dry-Run Actions

- Validate URL shape.
- Generate a sample payload.
- Write the expected response shape.
- Send only to a test endpoint with approval.

## Approval Required

- Triggering production workflows.
- Sending contact, customer, private source, or CRM data.
- Posting, scheduling, emailing, DMing, or mutating records through the webhook.
