# Manual deployment

> [!NOTE]
> VT does not allow continuous deployment for sharepoints.

Merge the reviewed change into `main`, then apply it manually in Power Apps or the VT Engage Alternative Breaks site (VT login required). See [ADR 0009](/docs/adr/0009-power-apps-app.md).

## Updating the app

1. Open the app in Power Apps Studio, make the change, and select **Save**. Participants keep the published version until you publish.
2. Check the [column names](/docs/schema.md) used by any changed formula.
3. Play the app and run the [acceptance checks](/docs/requirements.md#acceptance-checks) with test tasks.
4. Select **Publish**. To undo, restore an earlier version from the app's **Details > Versions**.
5. [Save a copy of the app](/power-apps/README.md#saving-a-copy) to the repo.
6. Tag the verified commit and list any manual changes in the release notes.
