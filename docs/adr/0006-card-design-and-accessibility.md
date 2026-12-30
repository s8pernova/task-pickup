# ADR 0006: Card design and accessibility

## Status

Accepted

## Date

2026-11-26

## Context

Participants need to compare tasks quickly. A Claimed badge can discourage people from joining a task that still has openings.

## Decision

Use the [gallery card](https://www.figma.com/design/1z88EOEgu3yly36MixMF3k/Task-Pickup?node-id=4-142) to show availability and open task details before signup.

Decision details:

- Lead with the trip or explicit **Alt. Breaks** label and Available, Full, or Closed. Show the viewer's own signup separately.
- Follow with title, description, work location, duration, deadline, and open spots. Omit empty fields and allow long titles to wrap.
- End with a capped stack of participants and vacant spots beside View task. Keep the count readable and make names available without hover. See the [card requirements](../requirements.md#task-gallery) for details.
