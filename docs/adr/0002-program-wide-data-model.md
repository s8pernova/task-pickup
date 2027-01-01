# ADR 0002: Program-wide data model

## Status

Accepted

## Date

2026-11-24

## Context

Tasks can serve one trip, several trips, or the whole program. A task may need several participants, each with their own progress and submission history.

## Decision

Use three shared lists across program cycles.

Decision details:

- Trips holds one item per trip, reused each year.
- Tasks holds instructions, trip associations, and capacity. Capacity is a positive integer that defaults to one. Leave it blank for a task anyone can join.
- Signups links one participant to one task and tracks their progress. Count occupied spots using the [signup lifecycle](0004-signup-integrity-and-lifecycle.md).
