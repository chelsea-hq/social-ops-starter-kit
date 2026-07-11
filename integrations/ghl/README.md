# GoHighLevel Adapter

Status: planned, dry-run first

Use GHL for CRM and workflow operations after assets are approved.

## Supported Concepts

- Contacts
- Tags
- Opportunities
- Pipeline stages
- Custom fields
- Workflow triggers
- Calendar links
- Lead source attribution

## Required Config

```env
GHL_API_KEY=
GHL_LOCATION_ID=
MARKETING_HUB_DRY_RUN=true
```

## Safe First Output

Version 1 should generate an action package, not mutate GHL:

```json
{
  "provider": "ghl",
  "dry_run": true,
  "actions": [
    {
      "type": "add_tag",
      "contact_email": "lead@example.com",
      "tag": "content-kit-request"
    }
  ]
}
```

## Human Gate

Do not create contacts, trigger workflows, send SMS/email, or move
opportunities without approval.

