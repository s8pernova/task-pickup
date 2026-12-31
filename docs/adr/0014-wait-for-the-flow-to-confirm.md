# ADR 0014: Wait for the flow to confirm a join

## Status

Proposed

## Date

2026-12-30

## Context

Joining a task runs a Power Automate flow that checks for an open spot and saves the signup. The app waits for the flow to reply, then reloads its lists. Until then, the buttons on every task are turned off, and the app feels stuck.

We first planned to show **You're in** before the flow replied. But the flow can refuse a join. Someone could see **You're in**, close the app, and never learn that they didn't get a spot.

## Decision

Show a spinner on the button until the flow replies, and lock only that task while it waits.

Decision details:

- **Join**, **Mark done**, and **Withdraw** all work this way.
- The spinner should appear as soon as someone clicks. The rest of the app should keep working, so people can join another task while they wait.
- When it works, the card changes and no message appears. The card already shows the result.
- When the flow refuses, the app shows an error that says why, such as "This task is full."
- If the flow doesn't reply, the app reloads its lists and checks whether the change was saved. It shows an error only if it wasn't. Trying again is safe, because the flow won't sign someone up twice.
- The flow still decides who gets a spot under [ADR 0004](0004-signup-integrity-and-lifecycle.md).
- The flow replies only after it finishes. An earlier reply would be faster, but the app couldn't tell people when a join failed.
