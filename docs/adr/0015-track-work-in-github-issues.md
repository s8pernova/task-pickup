# ADR 0015: Track work in GitHub Issues

## Status

Accepted

## Date

2026-12-31

## Context

A .md checklist doesn't show which item comes first, which ones a release needs, or how to tell when one is finished. Nothing links an item to the commit that finished it.

The project is already on GitHub, which has issues, milestones, and boards. It's small, so tracking has to take very little time.

## Decision

Track open work in GitHub Issues, and stop keeping to-do lists in Markdown.

Decision details:

- Each issue is one piece of work and says how to tell it's done. "A full task shows an error that says why" is better than "fix the errors."
- Each milestone is one goal, such as a release. The open issues in the current milestone are what's next. An issue without a milestone is an idea for later.
- Show each issue's status on a GitHub Project board. Keep only one or two in progress at a time.
- ADRs explain why. When a decision still needs building, open an issue that links to its ADR.
- Anyone who can see the repo can read its issues. Leave out participants' names, roster details, and screenshots of real signups.
- The [acceptance checks](../requirements.md#acceptance-checks) and [release steps](../deployment.md) stay in Markdown, since every release repeats them.
- Skip Jira, sprints, and estimates. They mostly help larger teams coordinate.
