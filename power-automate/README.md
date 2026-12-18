# Power Automate workflows

> [!NOTE]
> These workflows are proposed. See the [list schema](/docs/schema.md) for the columns they use.

## Signing up workflow

The Power Apps app starts this flow. The flow uses the owner's SharePoint connection. Give it a second owner. See [ADR 0009](/docs/adr/0009-power-apps-app.md).

A flow that replies to the app can't also limit itself to one run at a time. Power Automate refuses to save it with `InvalidConcurrencyConfiguration`. Until this is solved, two people who claim the last spot at the same moment could both get it. One possible fix is to recount after saving and withdraw the later signup.

Each click starts a new run, and Power Apps doesn't stop repeated clicks. Guard against them in two places:

- In the app, disable the button until the flow replies.
- In the flow, find the participant's signup by [`SignupKey`](/docs/schema.md#signups) and update it instead of adding another. Joining sets `Progress` to Claimed, and withdrawing sets it to Withdrawn. SharePoint rejects a second item with the same key.

1. Check the signed-in participant and their existing signup.
2. Check the task and count occupied spots in Signups. Make sure two people can't take the last spot. Skip the count when `Capacity` is blank.
3. Save the signup and refresh the card. A withdrawal frees a spot. Submitted and completed work still counts toward capacity.

## Updating the gallery

The first signup changes the task to **Claimed**. The card still shows **Available** until the last spot fills. Closing or archiving the task changes the badge to **Closed**.

If a refresh fails, rebuild [`Participants`](/docs/schema.md#tasks) from the current signups. Retrying the refresh should give the same counts. See [ADR 0007](/docs/adr/0007-signup-display-and-consistency.md).
