# ADR 0006: Card design and accessibility

## Status

Accepted

## Date

2026-11-26

## Context

Participants need to compare tasks quickly. A Claimed badge can discourage people from joining a task that still has openings.

## Decision

Use the task card to show availability and open task details before signup.

Decision details:

- Lead with the trip or explicit **Alt. Breaks** label and a badge, such as **Available** or **Full**. The badge shows **You're in** when the viewer has joined.
- Follow with title, description, work location, duration, deadline, and open spots. Omit empty fields and allow long titles to wrap.
- End with a capped stack of participants and vacant spots beside the button to join or mark it done. Keep the count readable and make names available without hover. See the [card requirements](../requirements.md#task-gallery) for details.
