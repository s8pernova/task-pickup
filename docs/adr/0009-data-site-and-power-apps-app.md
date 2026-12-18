# ADR 0009: Data site and Power Apps app

## Status

Accepted

## Date

2026-12-17

## Context

Every member of the Alternative Breaks site can edit its lists, including Task Pickup, and the site also holds rosters and documents. Participants need to join tasks without being able to change tasks or other people's signups. A formatter button can only change items the person can already edit, running a list flow requires edit access to that list, and list formatting limits the design.

## Decision

Keep Trips, Tasks, and Signups in a separate SharePoint site used only for data. Participants use a Power Apps app, which sends each change to a flow.

Decision details:

- Participants browse tasks, join, withdraw, and mark work done in the app. They don't need to visit the site.
- Give participants read access to all three lists, ideally through an existing group so access follows membership. Only task managers edit Tasks and Trips.
- The app starts a Power Automate flow that uses the owner's connection. The flow writes Signups and refreshes the task under [ADR 0004](0004-signup-integrity-and-lifecycle.md) and [ADR 0007](0007-signup-display-and-consistency.md).
- Keep at least two site owners, including someone from the program, and add co-owners to the app and flow. Before leaving, hand off the site and move the app to a new owner, which may need a Power Platform admin.
- Create the lists in the new site before building the app. Supersedes [ADR 0001](0001-platform-and-interface.md). Revisit if VT's site rules or participants' licenses block this.
