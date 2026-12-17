# ADR 0005: Development and releases

## Status

Superseded

## Date

2026-11-24

## Context

The initial access checks confirmed interactive reads of task list metadata. They left unattended deployment of the complete application unverified.

## Decision

Use the Microsoft browser tools for development and manual releases. Defer Git and automated deployment.

Decision details:

- Keep one decision per tab in the [original Google Doc](https://docs.google.com/document/d/1Bz8zrLcUYW8sldjqY88D02WJcrLBDz0MWc7HjKqDlNc).
- Preserve prior settings, test changes in Task Pickup [WIP], and record each release. Limit edits to Task Pickup resources.
- [ADR 0008](0008-source-control-and-manual-deployment.md) superseded this decision on 2026-12-16 when the project adopted Git.
