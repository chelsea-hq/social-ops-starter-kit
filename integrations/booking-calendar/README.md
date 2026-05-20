# Booking And Calendar Routing

Use this when a campaign, resource page, or website CTA routes to a booking
calendar.

## Env Vars

- `BOOKING_WIDGET_URL`
- `BOOKING_TEST_EMAIL`
- `GHL_CALENDAR_ID`
- `GHL_LOCATION_ID`

## What To Verify

- Public widget loads.
- Slots appear in the intended timezone.
- Staff/calendar owner is correct.
- Linked calendar receives the event.
- Conflict calendars block busy times.
- Confirmation email/text is correct.
- The source campaign or UTM is recorded when needed.

## Final Gate

Run a real test booking with the approved test email. Settings screens are not
enough; the test booking is the proof.

Do not include live account IDs, private calendar names, or customer data in a
shareable kit.
