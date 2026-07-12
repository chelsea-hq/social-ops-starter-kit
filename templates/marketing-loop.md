# Marketing Loop

```yaml
loop_id:
name:
brand:
owner:
status: draft
run_mode: manual_run
approval_status: needs_review
created_at:
updated_at:
goal:
check_cadence:
next_eligible_check:
action_condition:
dedupe_key:
cooldown:
state_path:
output_path:
```

## Purpose

- Outcome this loop should improve:
- Why repetition is useful:
- Why this cadence matches the signal:
- Person who will review or act on the result:

## Inputs

| Input | Source | Freshness requirement | Approved for use? |
| --- | --- | --- | --- |
| | | | |

## Loop Body

1. 
2. 
3. 

## Self-Check

Before recommending action, verify:

- tracking and source data are working,
- sample size is meaningful,
- the result is not explained by seasonality or a one-time event,
- the active brand and account scope are correct,
- claims and calculations can be traced to evidence.

## State And Idempotency

- State saved between runs:
- Stable deduplication key:
- Cooldown window:
- What counts as already handled:
- Recovery rule after a partial or ambiguous failure:

## Stop, Skip, And Escalate

- Skip when:
- Stop when:
- Escalate when:
- Disable after repeated errors when:

## Action Boundary

### Allowed Without Additional Approval

- Read approved local inputs.
- Write a local report or draft.
- Record `checked_no_action`.

### Requires Explicit Approval

- Publishing or scheduling.
- Sending email, SMS, or DMs.
- Spending or changing budgets.
- Website or production changes.
- CRM or external-account mutations.
- Enabling a recurring scheduler.

## Run Record

```yaml
checked_at:
signal_value:
self_check: pass / fail / inconclusive
action_condition_met: false
dedupe_status: new / already_handled / cooldown
decision: checked_no_action / draft_action / stopped / escalated
approval_status: not_needed / needs_review / approved / rejected
evidence:
next_eligible_check:
```

## Evidence And Notes

- 
