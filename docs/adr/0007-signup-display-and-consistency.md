# ADR 0007: Signup display and consistency

## Status

Proposed

## Date

2026-11-26

## Context

The gallery needs photos and an open spot count on each task. Individual participation lives in Signups, and a card may lag behind a recent claim.

## Decision

Keep Signups authoritative and use Power Automate to maintain a display summary on each task.

Decision details:

- Rebuild participants, signup count, remaining spots, and availability from current records after claims, withdrawals, capacity changes, and closure.
- Prevent older refreshes from overwriting newer results. Support rebuilding a stale summary after a failed update.
- Recheck the task and signup records when accepting a claim under [ADR 0004](0004-signup-integrity-and-lifecycle.md). A card showing an opening cannot reserve it.
