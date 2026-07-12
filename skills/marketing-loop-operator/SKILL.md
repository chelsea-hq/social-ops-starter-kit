---
name: marketing-loop-operator
description: Design or run repeatable marketing review loops with explicit cadence, action conditions, state, self-checks, stop conditions, and human approval gates.
argument-hint: "[goal, signal, or existing loop path]"
---

# Marketing Loop Operator

Use this skill when a marketing task should repeat because a real signal changes
over time. Do not create a loop merely because a task can be scheduled.

Before designing or running a loop, read:

- the active brand files,
- the active marketing context,
- `templates/marketing-loop.md`,
- `playbooks/performance-learning-loop.md`,
- `playbooks/approval-gates.md`.

## Decide Whether A Loop Is Appropriate

A useful loop has:

- one measurable outcome,
- a signal that changes on a realistic cadence,
- enough data to distinguish signal from noise,
- an owner who will review or act on the output,
- a safe place to store state and evidence.

Keep the work manual or one-time when strategy, positioning, creative direction,
or sparse data is the real constraint.

## Required Loop Contract

Every loop must define:

1. Goal and owner.
2. Check cadence.
3. Action condition.
4. Inputs and source status.
5. Ordered review steps.
6. Self-check before recommending action.
7. State, deduplication key, and cooldown.
8. Stop, skip, and escalation conditions.
9. Output path and approval status.

If any item is missing, create a draft loop spec instead of scheduling or
executing the loop.

## Action Boundary

The skill may autonomously:

- read approved local inputs,
- compare current results with the previous checkpoint,
- write a local report or draft,
- mark a run as checked with no action needed,
- recommend a next action.

The skill must stop for explicit approval before:

- publishing or scheduling,
- sending email, SMS, or DMs,
- spending or reallocating budget,
- changing a website or production configuration,
- modifying a CRM or external account,
- uploading private content to a third party,
- enabling a recurring automation.

## Run Procedure

1. Load the loop spec and previous checkpoint.
2. Verify that inputs are fresh, complete, and scoped to the active brand.
3. Check the signal at the declared cadence.
4. Run the self-check before interpreting the result.
5. If the action condition is false, record `checked_no_action` and stop.
6. If the action condition is true, check the deduplication key and cooldown.
7. Write the proposed action as a draft with supporting evidence.
8. Route gated actions to human review.
9. Record the run result and next eligible check time.

Never repeat an action because a previous run failed after the external side
effect may have occurred. Escalate ambiguous state for human review.

## Output

Write:

- the completed loop spec,
- a checkpoint record for each run,
- evidence used,
- the decision and reason,
- approval status,
- next eligible check time,
- any stop or escalation note.

Default all new loops to `draft` and `manual_run`. Enabling a scheduler is a
separate approval-gated action.
