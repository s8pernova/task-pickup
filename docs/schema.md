# List schema

> [!NOTE]
> This is the proposed schema for [Task Pickup](/docs/adr/0002-program-wide-data-model.md).
> Check the internal names in SharePoint before using them in a view or flow.

## Trips

Create one item per departure. Keep past trips for reference.

| Column         | Type   | Notes            |
| -------------- | ------ | ---------------- |
| `Title`        | Text   | Trip name        |
| `ProgramCycle` | Choice | e.g. Spring 2027 |
| `Active`       | Yes/No | Defaults to Yes  |

## Tasks

A task shares its capacity across all selected trips. Require a title, cycle, owner, scope, and capacity before publishing.

| Column               | Type              | Notes                                       |
| -------------------- | ----------------- | ------------------------------------------- |
| `Title`              | Text              | Task name                                   |
| `Description`        | Multiline text    | Card summary                                |
| `CompletionCriteria` | Multiline text    | What counts as finished                     |
| `ProgramCycle`       | Choice            | Same choices as Trips                       |
| `Scope`              | Choice            | Program-wide (default) or Trip-specific     |
| `Trips`              | Lookup (multiple) | Active trips in the same cycle, if specific |
| `WorkMode`           | Choice            | In person, Remote, or Flexible              |
| `TaskLocation`       | Text              | Where the work takes place                  |
| `EstimatedMinutes`   | Whole number      | Minimum 1                                   |
| `DueDate`            | Date only         | Work deadline                               |
| `Capacity`           | Whole number      | Minimum 1, defaults to 1                    |
| `TaskOwner`          | Person            | Participant contact                         |
| `Status`             | Choice            | Draft, Open, Claimed, Completed, Archived   |

Program-wide tasks leave `Trips` blank. Trip-specific tasks require at least one trip. Start new tasks in Draft.

### Gallery summary

[Power Automate](/power-automate/README.md) updates these columns from Signups.

| Column           | Type              | Notes                       |
| ---------------- | ----------------- | --------------------------- |
| `Participants`   | Person (multiple) | People holding spots        |
| `SignupCount`    | Whole number      | Occupied spots              |
| `SpotsRemaining` | Whole number      | Capacity minus signup count |
| `Availability`   | Choice            | Available, Full, or Closed  |

## Signups

Keep one item per participant per task. Reuse it when someone rejoins.

| Column            | Type           | Notes                                    |
| ----------------- | -------------- | ---------------------------------------- |
| `Title`           | Text           | Generated label if required              |
| `Task`            | Lookup         | Task ID                                  |
| `Participant`     | Person         | Signed-in participant                    |
| `SignupKey`       | Unique text    | Task ID and stable participant ID        |
| `Progress`        | Choice         | Claimed, Submitted, Completed, Withdrawn |
| `JoinedAt`        | Date and time  | Most recent signup                       |
| `SubmissionNotes` | Multiline text | Participant's notes                      |
| `SubmissionLink`  | Hyperlink      | Link to the work                         |
| `ReviewNotes`     | Multiline text | Reviewer feedback                        |

For existing tasks, check where `Trip` points before mapping it to `Trips`. Move each existing `Assignee` into Signups and verify the counts and dependent views and flows before retiring either field.
