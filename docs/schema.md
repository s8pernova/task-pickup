# List schema

> [!NOTE]
> This is the first version of the schema for [Task Pickup](/docs/adr/0002-program-wide-data-model.md).
> Check the internal names in SharePoint before using them in a view or flow.

| List    | Create it as        | Then rename it to       |
| ------- | ------------------- | ----------------------- |
| Trips   | `TaskPickupTrips`   | `Task Pickup - Trips`   |
| Tasks   | `TaskPickup`        | `Task Pickup - Tasks`   |
| Signups | `TaskPickupSignups` | `Task Pickup - Signups` |

Create columns with the exact names below. Renaming a list or column later only changes its label.

## Trips

Create one item per trip and reuse it each year.

| Column  | Type | Notes                      |
| ------- | ---- | -------------------------- |
| `Title` | Text | Required, e.g. DR (Winter) |

Give each trip its own title. If two trips go to the same place, add the season, such as DR (Winter) and DR (Summer).

The app gives trips their colors in the order they were added, so there's no color column. Alt. Breaks tasks (no trip) always use maroon. Keep trips that aren't running this year, because deleting one changes the colors of trips added after it.

## Tasks

| Column             | Type           | Notes                                            |
| ------------------ | -------------- | ------------------------------------------------ |
| `Title`            | Text           | Required, task name                              |
| `Description`      | Multiline text | Plain text, including what counts as finished    |
| `Trip`             | Lookup         | Trips `Title`. Blank means Alt. Breaks (no trip) |
| `TaskLocation`     | Text           | Where the work takes place                       |
| `EstimatedMinutes` | Whole number   | Minimum 1                                        |
| `DueDate`          | Date only      | Work deadline                                    |
| `Capacity`         | Whole number   | Minimum 1, defaults to 1. Blank means no limit   |
| `Status`           | Choice         | Draft (default), Open, Completed, Cancelled      |
| `Participants`     | Person         | Multiple, people only. Everyone with a spot      |

> [!NOTE]
> Don't edit `Participants` by hand. [Power Automate](/power-automate/README.md) rebuilds it from Signups each time someone joins, withdraws, or marks the task done, so anyone added by hand is removed.

The card works out open spots from `Capacity` minus the number of participants. An Open task shows **Available** until it has no spots left, then **Full**. A task with no `Capacity` stays **Available** and shows no spot count.

## Signups

Keep one item per participant per task. Reuse it when someone rejoins.

| Column        | Type   | Notes                                                   |
| ------------- | ------ | ------------------------------------------------------- |
| `Title`       | Text   | Not required                                            |
| `Task`        | Lookup | Required, Tasks `Title`                                 |
| `Participant` | Person | Required, one person                                    |
| `SignupKey`   | Text   | Required, unique, made from the task ID and participant |
| `Progress`    | Choice | Claimed (default), Completed, Withdrawn                 |

Claimed and Completed signups hold a spot. Withdrawn signups free it.
