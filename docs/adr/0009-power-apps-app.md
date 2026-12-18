# ADR 0009: Power Apps app

## Status

Accepted

## Date

2026-12-17

## Context

Every member of the Alternative Breaks site can edit its lists, including Task Pickup, and the site also holds rosters and documents. Participants need a simple way to join tasks, and ideally shouldn't be able to change tasks or other people's signups. A formatter button can only change items the person can already edit, running a list flow requires edit access to that list, and list formatting limits the design. VT doesn't let members create sites, so the lists can't move to a site of their own.

## Decision

Keep Trips, Tasks, and Signups in the [VT Engage Alternative Breaks site](https://virginiatech.sharepoint.com/sites/VTEngageAlternativeBreaks). Participants use a Power Apps app, which sends each change to a flow.

Decision details:

- Participants browse tasks, join, withdraw, and mark work done in the app. They don't need to open the lists.
- The lists keep the site's permissions for now, so members can still edit them directly. Later, a site owner can give the lists their own permissions so participants only read them and only task managers edit Tasks and Trips.
- The app starts a Power Automate flow that uses the owner's connection. The flow writes Signups and refreshes the task under [ADR 0004](0004-signup-integrity-and-lifecycle.md) and [ADR 0007](0007-signup-display-and-consistency.md).
- Add co-owners to the app and flow. Before leaving, move the app to a new owner, which may need a Power Platform admin.
- Supersedes [ADR 0001](0001-platform-and-interface.md). Revisit if participants' licenses block this.
