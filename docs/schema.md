# List schema

> [!NOTE]
> This is the first version of the schema for [Task Pickup](/docs/adr/0002-program-wide-data-model.md).
> Check the internal names in SharePoint before using them in a view or flow.

| List    | Create it as        | Then rename it to             |
| ------- | ------------------- | ----------------------------- |
| Trips   | `TaskPickupTrips`   | `Task Pickup - Trips [WIP]`   |
| Tasks   | `TaskPickup`        | `Task Pickup - Tasks [WIP]`   |
| Signups | `TaskPickupSignups` | `Task Pickup - Signups [WIP]` |

Create columns with the exact names below. Renaming a list or column later only changes its label.

## Trips

Create one item per trip per program cycle. Add an **Alt. Breaks** item each cycle for program-wide tasks. Keep past trips for reference.

| Column         | Type   | Notes                      |
| -------------- | ------ | -------------------------- |
| `Title`        | Text   | Required, trip name        |
| `ProgramCycle` | Text   | Required, e.g. Spring 2027 |
| `Active`       | Yes/No | Defaults to Yes            |

## Tasks

| Column             | Type           | Notes                                             |
| ------------------ | -------------- | ------------------------------------------------- |
| `Title`            | Text           | Required, task name                               |
| `Description`      | Multiline text | Plain text, including what counts as finished     |
| `Trip`             | Lookup         | Required, Trips `Title`. Also show `ProgramCycle` |
| `TaskLocation`     | Text           | Where the work takes place                        |
| `EstimatedMinutes` | Whole number   | Minimum 1                                         |
| `DueDate`          | Date only      | Work deadline                                     |
| `Capacity`         | Whole number   | Required, minimum 1, defaults to 1                |
| `Status`           | Choice         | Draft (default), Open, Completed, Cancelled       |

The program cycle comes from the trip, so don't add a separate column for it.

### Gallery summary

[Power Automate](/power-automate/README.md) updates this column from Signups.

| Column         | Type              | Notes                             |
| -------------- | ----------------- | --------------------------------- |
| `Participants` | Person (multiple) | Everyone with a spot, people only |

The card works out the rest. Open spots are `Capacity` minus the number of participants. An Open task shows **Available** until it has no spots left, then **Full**.

## Signups

Keep one item per participant per task. Reuse it when someone rejoins.

| Column        | Type   | Notes                                         |
| ------------- | ------ | --------------------------------------------- |
| `Title`       | Text   | Not required                                  |
| `Task`        | Lookup | Required, Tasks `Title`                       |
| `Participant` | Person | Required, one person                          |
| `SignupKey`   | Text   | Unique, made from the task ID and participant |
| `Progress`    | Choice | Claimed (default), Completed, Withdrawn       |

Claimed and Completed signups hold a spot. Withdrawn signups free it.
