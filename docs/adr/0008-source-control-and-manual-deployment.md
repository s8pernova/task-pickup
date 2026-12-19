# ADR 0008: Source control and manual deployment

## Status

Accepted

## Date

2026-12-16

## Context

Custom gallery formatting and related list changes need reviewable history and a way to restore earlier versions. Git provides both while releases still require access to the Microsoft browser tools.

## Decision

Supersede [ADR 0005](0005-development-and-releases.md). Version the project in Git and release manually.

Decision details:

- Keep requirements, the intended schema, operating instructions, a copy of the app, and ADRs in Git. Use Figma for visual design.
- Review changes on branches. Merge approved revisions into `main` and apply them only to the intended Task Pickup resources.
- Follow the [release procedure](../deployment.md) and tag the exact commit after verification. Revisit automated deployment when a scoped deployment identity is available.
- On 2026-12-18 the SharePoint view formatting was removed, since participants use the app under [ADR 0009](0009-power-apps-app.md). The `sharepoint-views-final` tag holds its last version.
