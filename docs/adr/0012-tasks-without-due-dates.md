# ADR 0012: Tasks without due dates

## Status

Accepted

## Date

2026-12-29

## Context

Some work has no real deadline, so `DueDate` is optional. [ADR 0010](0010-overdue-tasks.md) uses the due date to clear old tasks from the task list. A task without one never becomes overdue, so it stays in the list until someone closes it, even for people who have finished it.

## Decision

Allow tasks with no due date, show them first in the task list, and keep them in it until a task manager closes them.

Decision details:

- Leave `DueDate` blank only when the work has no deadline. Don't enter a placeholder date.
- When the list is sorted by due date, which is the default, show these tasks above every dated task, A to Z.
- Leave the date off the card and the task details. These tasks are never marked **Due soon** or **Overdue**.
- People can join while the task is Open and has a spot.
- Leave these tasks out of the calendar and **Due this week**. They get their own **Dateless** filter under [ADR 0013](0013-task-list-filters.md).
- A participant who marks one done still sees it, marked **Done**, until a task manager closes it.
- Task managers close these tasks by setting `Status` to Completed or Cancelled. At the end of each program cycle, they review every Open task with no due date and close it, give it a date, or leave it open.
- If a task manager adds a due date later, ADR 0010 applies from then on.
