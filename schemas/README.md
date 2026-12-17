# SharePoint gallery schemas

VS Code uses these [Microsoft SharePoint v2 schemas](https://github.com/microsoft/json-schemas/tree/main/sp/v2) for `sharepoint/views/*.json` through [workspace settings](../.vscode/settings.json). Only paste the view JSON into SharePoint.

To refresh, download the [tile](https://developer.microsoft.com/json-schemas/sp/v2/tile-formatting.schema.json), [column](https://developer.microsoft.com/json-schemas/sp/v2/column-formatting.schema.json), and [command bar](https://developer.microsoft.com/json-schemas/sp/v2/command-bar-formatting.schema.json) schemas together. Keep cross-file `$ref` paths relative. In the command bar schema, replace `#definitions/expression` with `#/definitions/expression` if Microsoft still ships the missing slash.

Microsoft's [MIT license](LICENSE) applies to the three schemas.
