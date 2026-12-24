# ADR 0011: Power Platform CLI for flows

## Status

Accepted

## Date

2026-12-24

## Context

Building the signup flow in the Power Automate designer is slow. Each step and expression is added by hand, and the result can't be reviewed as a diff. The Power Platform CLI (`pac`) can export and import flows as JSON, but only flows in a solution. On 2026-12-24 we confirmed that a regular VT account can sign in to `pac` and import a flow into the Personal Productivity environment.

## Decision

Edit the signup flow as JSON and deploy it with `pac`. Keep building the app in Power Apps Studio.

Decision details:

- `TaskPickupSignup` lives in the unmanaged `TaskPickup` solution. The solution is a label for exporting and importing. Deleting it doesn't delete the flow.
- A person runs each import under their own VT sign-in, following the [release procedure](../deployment.md#updating-the-flow). This keeps releases manual under [ADR 0008](0008-source-control-and-manual-deployment.md).
- Export before each change. Edits made in the designer are lost if an older copy is imported over them.
- All VT makers share this environment. With the standard maker role they can see, edit, and delete any solution, but only open flows they own or that are shared with them. They can also read environment variables, so never store secrets there.
- If VT blocks `pac`, go back to the designer. The flow keeps running either way.
