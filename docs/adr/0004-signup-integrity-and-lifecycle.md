# ADR 0004: Signup integrity and lifecycle

## Status

Proposed

## Date

2026-11-24

## Context

Two people can claim the last spot at once. A task can also have participants and still have vacancies.

## Decision

Use one controlled Power Automate process to validate claims and distinguish task status, availability, and individual progress.

Decision details:

- Check eligibility, duplicates, and capacity together. Concurrent requests for the last spot must yield one accepted signup. Retrying a request must preserve the original outcome.
- A published task moves from Open to Claimed on its first signup. It stays Available until full. Recalculate both values after a withdrawal.
- Participants submit work for review. Reviewers accept or return it. Managers close or archive tasks. Confirm the review policy with Raymon before implementation.
