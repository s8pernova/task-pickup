# ADR 0014: Show joins right away

## Status

Proposed

## Date

2026-12-29

## Context

Joining a task runs a Power Automate flow that checks for an open spot and saves the signup. The app waits for the flow to reply, then reloads its lists. Until then, the person can't tell whether joining worked, and the app feels stuck.

## Decision

Show a join as soon as someone clicks **Join**, before the flow confirms it.

Decision details:

- The task should give the **You're In** feedback right away.
- The flow still decides who gets a spot under [ADR 0004](0004-signup-integrity-and-lifecycle.md). Showing a join early doesn't reserve a spot, so it can't overbook a task.
- If the flow refuses the join or fails, change the task back and show a message saying why.
- When two people want the last spot, one of them may briefly see **You're in** before it changes back. We accept this because it should be rare.
- **Mark done** and **Withdraw** show **Saving…** until the flow confirms them. Changing either one back would be more confusing than a short wait.
- The flow replies only after it finishes. An earlier reply would be faster, but the app couldn't tell people when a join failed.
