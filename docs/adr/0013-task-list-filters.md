# ADR 0013: Task list filters

## Status

Proposed

## Date

2026-12-29

## Context

The design has a row of buttons above the task list: **All**, **Has open spots**, **Due this week**, and **Mine**. Only one can be on at a time, so nobody can ask for tasks due this week that still have open spots. [ADR 0012](0012-tasks-without-due-dates.md) also needs a way to find tasks with no due date.

## Decision

Turn the buttons into checkboxes, so people can combine them, and add **Dateless**.

Decision details:

- The buttons are **Has open spots**, **Due this week**, **Dateless**, and **Mine**. Each turns on and off separately and shows a checkmark when it's on, so color isn't the only sign.
- Remove **All**. When nothing is checked, the list shows every task.
- **Has open spots** and **Mine** each narrow the list. Checking both shows only tasks that match both.
- Date choices add together. Checking **Due this week** and **Dateless** shows tasks that match either one, since no task can be both. A day picked in the calendar is added the same way.
- Search and the sidebar's program cycle, trip, and time filters still narrow whatever the buttons show.
- Keep the count on each button. It follows search and those sidebar filters, but not the other buttons, so the numbers don't change as people check them.
- When nothing matches, show the empty state with **Clear filters**.
- **Sort** stays a separate dropdown with one choice at a time, and **Due date** is the default. It orders the tasks the filters leave.
