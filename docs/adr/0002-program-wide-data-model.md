# ADR 0002: Program-wide data model

## Status

Proposed

## Date

2026-11-24

## Context

Tasks can serve one trip, several trips, or the whole program. A task may need several participants, each with their own progress and submission history.

## Decision

Use three shared lists across program cycles.

Decision details:

- Trips identifies each departure and its program cycle.
- Tasks holds instructions, trip associations, and capacity. Capacity is a positive integer that defaults to one. Leave it blank for a task anyone can join.
- Signups links one participant to one task and tracks their progress. Count occupied spots using the [signup lifecycle](0004-signup-integrity-and-lifecycle.md).
