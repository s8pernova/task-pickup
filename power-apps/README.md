# Power Apps app

The participant app, built in Power Apps Studio. See [ADR 0009](/docs/adr/0009-power-apps-app.md).

| Path               | What it is                                                     |
| ------------------ | -------------------------------------------------------------- |
| `TaskPickup.msapp` | The whole app, for restoring                                   |
| `Src/`             | The app's code, unpacked from the `.msapp` for reviewing diffs |

Make changes in Studio. These files are a copy.

## Saving a copy

After each publish:

1. In Studio, open the arrow next to **Save** and select **Download a copy**.
2. Replace `power-apps/TaskPickup.msapp` with the download.
3. From the repo root, refresh the code:

    ```bash
    rm -rf power-apps/Src && unzip -qq power-apps/TaskPickup.msapp 'Src\\*' -x 'Src\\_EditorState.pa.yaml' -d power-apps
    ```

    The `.msapp` is zipped on Windows, so `unzip` warns that it uses backslashes. The files still unpack.

4. Commit both with the release.

## Restoring

To go back to a recent version, restore it from the app's **Details > Versions** in Power Apps.

If the app is gone or needs a new owner:

1. Open Power Apps Studio and select **File > Open > Browse**.
2. Choose `TaskPickup.msapp`, then **Save**.
3. Reconnect the three lists and the flow if Studio asks, then **Publish**.
