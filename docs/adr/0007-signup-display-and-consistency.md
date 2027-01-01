# ADR 0007: Signup display and consistency

## Status

Accepted

## Date

2026-11-26

## Context

The gallery needs photos and an open spot count on each task. Individual participation lives in Signups, and a card may lag behind a recent claim.

## Decision

Keep Signups authoritative and use Power Automate to maintain a display summary on each task.

Decision details:

- Rebuild the task's participants from Signups each time someone joins, withdraws, or marks it done. The app works out open spots and availability from them.
- Prevent older refreshes from overwriting newer results. Support rebuilding a stale summary after a failed update.
- Recheck the task and signup records when accepting a claim under [ADR 0004](0004-signup-integrity-and-lifecycle.md). A card showing an opening cannot reserve it.
