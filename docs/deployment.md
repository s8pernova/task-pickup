# Manual deployment

> [!NOTE]
> VT does not allow continuous deployment for sharepoints.

Merge the reviewed change into `main`, then apply it manually in Power Apps, with the Power Platform CLI, or in the VT Engage Alternative Breaks site (VT login required). See [ADR 0009](/docs/adr/0009-power-apps-app.md).

## Updating the app

1. Open the app in Power Apps Studio, make the change, and select **Save**. Participants keep the published version until you publish.
2. Check the [column names](/docs/schema.md) used by any changed formula.
3. Play the app and run the [acceptance checks](/docs/requirements.md#acceptance-checks) with test tasks.
4. Select **Publish**. To undo, restore an earlier version from the app's **Details > Versions**.
5. [Save a copy of the app](/power-apps/README.md#saving-a-copy) to the repo.
6. Tag the verified commit and list any manual changes in the release notes.

## Updating the flow

The signup flow is edited as JSON and imported with the Power Platform CLI (`pac`). See [ADR 0011](/docs/adr/0011-power-platform-cli-for-flows.md).

Set up once. `pac` needs the .NET 10 SDK:

```bash
dotnet tool install --global Microsoft.PowerApps.CLI.Tool
~/.dotnet/tools/pac auth create --name vt --deviceCode
~/.dotnet/tools/pac env list
```

Check that `env list` marks **Personal Productivity** as active. Don't pass its `Default-…` ID to `auth create`, which rejects it.

For each change:

1. Export the current flow. Keep this file as the backup:

    ```bash
    ~/.dotnet/tools/pac solution export --name TaskPickup --path TaskPickup-backup.zip
    ```

2. Unzip a copy, edit the JSON in `Workflows/`, and raise `<Version>` in `solution.xml`. Zip the contents again as `TaskPickup.zip`, with `solution.xml` at the top level.
3. Import it. This replaces the live flow right away:

    ```bash
    ~/.dotnet/tools/pac solution import --path TaskPickup.zip --activate-plugins
    ```

4. In Power Automate, check that the flow is on. Then run the [acceptance checks](/docs/requirements.md#acceptance-checks) from the app with test tasks.
5. To undo, raise the version in the backup and import it.
