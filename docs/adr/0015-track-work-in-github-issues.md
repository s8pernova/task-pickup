# ADR 0015: Track work in GitHub Issues

## Status

Accepted

## Date

2026-12-31

## Context

"What's next" is literally just a .md checklist. It doesn't show which item comes first, which ones the first release needs, or how to tell when one is finished. Nothing links an item to the commit that finished it.

The project is already on GitHub, which has issues, milestones, and boards. One person works on it, so tracking has to take very little time.

## Decision

Track open work in GitHub Issues, and stop keeping to-do lists in Markdown.

Decision details:

- Each issue is one piece of work and says how to tell it's done. "The dots are centered in the circle, as in Figma" is better than "fix the circle."
- Start with one milestone, **First release**. Its open issues are what's next. An issue without a milestone is an idea for later.
- Show status on one GitHub Project board shared with the owner's other repos: **Backlog**, **Todo**, **In Progress**, and **Done**. Keep one or two issues in progress at a time.
- ADRs explain why. When a decision still needs building, open an issue that links to its ADR.
- This repo is public, so its issues are too. Leave out participants' names, roster details, and screenshots of real signups.
- Create issues for the open items on the current checklist. Don't move the finished ones.
- The [acceptance checks](../requirements.md#acceptance-checks) and [release steps](../deployment.md) stay in Markdown, since every release repeats them.
- Skip Jira, sprints, and estimates. Revisit if a second person starts contributing regularly.
