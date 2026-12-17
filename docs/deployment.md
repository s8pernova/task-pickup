# Manual deployment

> [!NOTE]
> VT does not allow continuous deployment for sharepoints.

Merge the reviewed change into `main`, then apply it manually in [Task Pickup [WIP]](https://virginiatech.sharepoint.com/sites/VTEngageAlternativeBreaks/Lists/Task%20Pickup%20WIP/AllItems.aspx) (VT login required).

## Updating a view

1. Open **Task gallery** or **My tasks**. Save a copy of the current formatting.
2. Check the [column names](/docs/schema.md) and make sure the view includes every field the formatter uses.
3. Go to **Format current view > Advanced mode**. Paste the matching [view JSON](/sharepoint/views/) and select **Preview**.
4. Run the [acceptance checks](/docs/requirements.md#acceptance-checks) with test tasks. Save, reload, and check the view as a participant.
5. Tag the verified commit and list any manual changes in the release notes.
