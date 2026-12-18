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

Create one item per trip per program cycle. Keep past trips for reference.

| Column         | Type       | Notes                                 |
| -------------- | ---------- | ------------------------------------- |
| `Title`        | Text       | Required, e.g. Dominican Republic     |
| `ProgramCycle` | Choice     | Required, e.g. Spring 2027            |
| `TripName`     | Calculated | e.g. Dominican Republic (Spring 2027) |

`TripName` returns a single line of text. It tells apart trips with the same title:

```text
=IF([ProgramCycle]="",[Title],[Title]&" ("&[ProgramCycle]&")")
```

SharePoint can't block duplicate trips here, so check that the trip and cycle don't already exist before adding one.

## Tasks

| Column             | Type           | Notes                                            |
| ------------------ | -------------- | ------------------------------------------------ |
| `Title`            | Text           | Required, task name                              |
| `Description`      | Multiline text | Plain text, including what counts as finished    |
| `Trip`             | Lookup         | Trips `TripName`. Blank means all of Alt. Breaks |
| `TaskLocation`     | Text           | Where the work takes place                       |
| `EstimatedMinutes` | Whole number   | Minimum 1                                        |
| `DueDate`          | Date only      | Work deadline                                    |
| `Capacity`         | Whole number   | Minimum 1, defaults to 1. Blank means no limit   |
| `Status`           | Choice         | Draft (default), Open, Completed, Cancelled      |
| `Participants`     | Person         | Multiple, people only. Everyone with a spot      |

The program cycle comes from `TripName`, so don't add a separate column for it.

> [!NOTE]
> Fill in `Participants` by hand for now. [Power Automate](/power-automate/README.md) will update it from Signups later.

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
