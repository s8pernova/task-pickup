# ADR 0001: Platform and interface

## Status

Superseded

## Date

2026-11-24

## Context

Alternative Breaks needs one place for participants to find work across trips. The existing VT Engage workspace already gives participants a common entry point and VT sign-in.

## Decision

Build the prototype in the VT Engage Alternative Breaks SharePoint site.

Decision details:

- Store tasks in SharePoint lists and present them in a formatted gallery.
- Use Power Automate for validated actions and notifications. Enforce access through permissions and workflow checks.
- Limit changes to Task Pickup resources. Revisit Power Apps or a standalone interface if the gallery cannot support the participant experience.
- [ADR 0009](0009-data-site-and-power-apps-app.md) superseded this decision on 2026-12-17 with a separate data site and a Power Apps app.
