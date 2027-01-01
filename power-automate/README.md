# Power Automate workflows

> [!NOTE]
> See the [list schema](/docs/schema.md) for the columns these workflows use.

## Signing up workflow

The Power Apps app starts this flow. [ADR 0009](/docs/adr/0009-power-apps-app.md) covers whose SharePoint connection it uses and who owns it.

A flow that replies to the app can't also limit itself to one run at a time. Power Automate refuses to save it with `InvalidConcurrencyConfiguration`. To stop two people from both getting the last spot, the flow recounts after saving and withdraws the later signup.

Each click starts a new run, and Power Apps doesn't stop repeated clicks. Guard against them in two places:

- In the app, disable the button until the flow replies.
- In the flow, find the participant's signup by [`SignupKey`](/docs/schema.md#signups) and update it instead of adding another. Joining sets `Progress` to Claimed, and withdrawing sets it to Withdrawn. SharePoint rejects a second item with the same key.

1. Check the signed-in participant and their existing signup.
2. Check the task and count occupied spots in Signups. Make sure two people can't take the last spot. Skip the count when `Capacity` is blank.
3. Save the signup and refresh the card. A withdrawal frees a spot. Completed work still counts toward capacity.

## Updating the gallery

The flow updates the people on a task after each change, and the app works out the open spots from them. The card shows **Available** until the last spot fills. Completed and cancelled tasks leave the gallery.

If a refresh fails, rebuild [`Participants`](/docs/schema.md#tasks) from the current signups. Retrying the refresh should give the same counts. See [ADR 0007](/docs/adr/0007-signup-display-and-consistency.md).
