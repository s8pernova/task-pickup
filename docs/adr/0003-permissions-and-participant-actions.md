# ADR 0003: Permissions and participant actions

## Status

Proposed

## Date

2026-11-24

## Context

Participants need to claim and submit their own work. Inherited site permissions may also let them edit task definitions. Hiding controls leaves those permissions in place.

## Decision

Separate participant actions, task management, and flow maintenance.

Decision details:

- Participants read published tasks and request actions on their own signups. Verify the signed-in caller and permitted action before each write.
- Task managers maintain tasks. Only explicitly authorized maintainers may change flows.
- Check effective access on each Task Pickup list with an ordinary participant account. Set up access on the data site under [ADR 0009](0009-data-site-and-power-apps-app.md).
