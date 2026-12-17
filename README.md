# Task Pickup

Task Pickup helps VT Engage Alternative Breaks participants find work across trips and claim an open spot. Task managers publish work, set capacity, and review submissions.

**Prototype status.** The existing SharePoint list is [Task Pickup [WIP]](https://virginiatech.sharepoint.com/sites/VTEngageAlternativeBreaks/Lists/Task%20Pickup%20WIP/AllItems.aspx) (VT login required). The [gallery card](docs/concept-art/gallery-card.png) is the design reference. The three-list schema, participant permissions, and signup flows are proposals. Both view files are empty placeholders. The first release still needs a working formatter and verification in SharePoint.

<p style="text-align: center;">
    <img src="docs/concept-art/gallery-card.png" width="300">
</p>

## Project guide

| When you need to…                                  | Start here                                                 |
| -------------------------------------------------- | ---------------------------------------------------------- |
| Understand the participant and manager experience  | [Requirements and acceptance checks](docs/requirements.md) |
| Create or change columns, lookups, or choices      | [List schema](docs/schema.md)                              |
| Understand claims, withdrawals, and failed updates | [Power Automate workflows](power-automate/README.md)       |
| Preview, publish, or restore a change              | [Manual deployment](docs/deployment.md)                    |
| Change a design decision                           | [Decision records](#decision-records)                      |
