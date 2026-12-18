# Task Pickup

Task Pickup helps VT Engage Alternative Breaks participants find work across trips and claim an open spot. Task managers publish work, set capacity, and review submissions.

**Prototype status.** The three lists are in the [VT Engage Alternative Breaks site](https://virginiatech.sharepoint.com/sites/VTEngageAlternativeBreaks) (VT login required) for now. They will move to a separate Task Pickup site that only holds data, and participants will use a Power Apps app ([ADR 0009](docs/adr/0009-data-site-and-power-apps-app.md)). The [gallery card](docs/concept-art/gallery-card.png) is the design reference. Participant permissions, the app, and the signup flows are proposals. The first release still needs verification in SharePoint.

<p style="text-align: center;">
    <img src="docs/concept-art/gallery-card.png" width="300">
</p>

## Project guide

| When you need to…                                  | Start here                                                 |
| -------------------------------------------------- | ---------------------------------------------------------- |
| Understand the participant and manager experience  | [Requirements and acceptance checks](docs/requirements.md) |
| Create or change columns, lookups, or choices      | [List schema](docs/schema.md)                              |
| Understand claims, withdrawals, and failed updates | [Power Automate workflows](power-automate/README.md)       |
| Set up the site, permissions, and app              | [ADR 0009](docs/adr/0009-data-site-and-power-apps-app.md)  |
| Preview, publish, or restore a change              | [Manual deployment](docs/deployment.md)                    |
| Change a design decision                           | [Decision records](docs/adr/)                              |

## Tool stack

### SharePoint lists

Basically just the database. Trips, Tasks, and Signups live in a separate Task Pickup site. Participants can only read them.

### Power Apps canvas app

The frontend, built in Power Apps Studio. Participants browse tasks, join, withdraw, and mark work done here.

### Power Automate flow

The backend. The app sends each change to the flow, which checks it and saves it to the lists.
