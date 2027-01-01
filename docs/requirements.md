# Requirements

Task Pickup covers all Alternative Breaks trips and program-wide work. Task managers publish tasks and set capacity. Participants choose their own tasks and submit their work for review.

## Task gallery

- Search by task, trip, location, or participant. Filter by trip, due date, and estimated effort, and with the buttons in [ADR 0013](adr/0013-task-list-filters.md).
- List trips by how many open tasks they have, most first, then A to Z. Show the top 4 until the user expands the list. Each trip's bar uses the highest count in the list as its maximum.
- Show the trip, or **Alt. Breaks** for tasks with no trip. Include the title, description, availability, and open spots when the task has a limit. Leave out missing details like location or due date.
- Show first names on cards and full names in the details sidebar. On cards, list participants as "Just you", "You and Morgan", or "You and 3 others" once there are three or more. Use "You and 1 other" when the first name doesn't fit. Leave out the open count when "You and 3 others" needs the space. Show two avatars, then "…". Hovering over a person shows their full name, and hovering over "…" lists everyone.
- In the task details, show the due date, effort, and location only when they're filled in. Show open spots with the people list.
- Select a card to see the full description, who posted the task, and participant names. See [ADR 0006](adr/0006-card-design-and-accessibility.md).

## Signing up

1. Select **Join** and wait for confirmation.
2. Use the **Mine** filter to see your tasks. Open one to withdraw, or mark it done and submit notes or a link.
3. A reviewer accepts the work or returns it with feedback. The task manager closes the task.

## Acceptance checks

- One signup on a three-person task shows **Available** and **2 open**. The participant sees **You're in**.
- A task with no capacity shows **Available** with no spot count, and never fills.
- If two people claim the last spot, only one succeeds. Retrying a claim never takes a second spot.
- Participants can only change their own signup. Only authorized managers and maintainers can edit tasks and flows, respectively.
- The card stays readable with a long title, a missing photo, or no deadline. Participant names are accessible without hovering.
