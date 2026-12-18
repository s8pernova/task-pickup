# ADR 0010: Overdue tasks

## Status

Proposed

## Date

2026-12-18

## Context

The app shows every Open task due today or later. A task can pass its due date while it still has open spots, or while people who joined haven't finished it.

## Decision

Hide a task from the task list once its due date passes, but keep it for the people who joined it.

Decision details:

- The task list shows Open tasks due today or later, plus tasks with no due date.
- Nobody can join an overdue task.
- A participant who joined an overdue task and hasn't marked it done still sees it under **Mine**, marked **Overdue**, until they mark it done or withdraw.
- Task managers find overdue Open tasks in the Tasks list. They move the due date, or set `Status` to Completed or Cancelled. The app never changes `Status` on its own.
