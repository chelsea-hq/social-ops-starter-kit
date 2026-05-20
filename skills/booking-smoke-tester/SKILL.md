---
name: booking-smoke-tester
description: Prepare and verify booking/calendar routing plans for GHL or embedded calendar widgets.
argument-hint: "[booking page or calendar]"
---

# Booking Smoke Tester

Read:

- `integrations/booking-calendar/README.md`
- `ENVIRONMENT.md`

Check:

- booking widget URL,
- visible slots and timezone,
- calendar owner/staff mapping,
- linked calendar,
- conflict calendars,
- confirmation destination,
- test-booking result.

Rules:

- Do not assume settings prove routing.
- A real test booking is the final gate.
- Use a test email and cancel/delete test data after approval.
- Do not expose account IDs or private calendar details in public docs.
