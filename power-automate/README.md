# Power Automate workflows

> [!NOTE]
> These workflows are proposed. See the [list schema](/docs/schema.md) for the columns they use.

## Signing up workflow

1. Check the signed-in participant and their existing signup.
2. Check the task and count occupied spots in Signups. Process claims, withdrawals, and capacity changes one at a time so two people can't take the last spot.
3. Save the signup and refresh the card. A withdrawal frees a spot. Submitted and completed work still counts toward capacity.

## Updating the gallery

The first signup changes the task to **Claimed**. The card still shows **Available** until the last spot fills. Closing or archiving the task changes the badge to **Closed**.

If a refresh fails, rebuild the [gallery summary](/docs/schema.md#gallery-summary) from the current signups. Retrying the refresh should give the same counts. See [ADR 0007](/docs/adr/0007-signup-display-and-consistency.md).
