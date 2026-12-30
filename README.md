<p align="center">
  <img src="design/branding/logos/task-pickup-light-v2.png" alt="Task Pickup logo" width="250">
</p>

Task Pickup helps VT Engage Alternative Breaks participants find work across trips and claim an open spot. Task managers publish work, set capacity, and review submissions.

**Prototype status.** The three lists are in the [VT Engage Alternative Breaks site](https://virginiatech.sharepoint.com/sites/VTEngageAlternativeBreaks) (VT login required). Participants will use a Power Apps app ([ADR 0009](docs/adr/0009-power-apps-app.md)). The [gallery card](design/mockups/gallery-card.png) is the design reference. Participant permissions, the app, and the signup flows are proposals. The first release still needs verification in SharePoint.

![Task Pickup prototype with trip filters, a calendar, and open tasks](design/mockups/high-fidelity-prototype.png)

## Project guide

| When you need to…                                  | Start here                                                 |
| -------------------------------------------------- | ---------------------------------------------------------- |
| Understand the participant and manager experience  | [Requirements and acceptance checks](docs/requirements.md) |
| Create or change columns, lookups, or choices      | [List schema](docs/schema.md)                              |
| Understand claims, withdrawals, and failed updates | [Power Automate workflows](power-automate/README.md)       |
| Set up list permissions and the app                | [ADR 0009](docs/adr/0009-power-apps-app.md)                |
| Preview, publish, or restore a change              | [Manual deployment](docs/deployment.md)                    |
| Change the signup flow                             | [Updating the flow](docs/deployment.md#updating-the-flow)  |
| Save or restore a copy of the app                  | [Power Apps app](power-apps/README.md)                     |
| Browse UI mockups and logo designs                 | [Mockups](design/mockups/) · [Branding](design/branding/)  |
| Change a design decision                           | [Decision records](docs/adr/)                              |

## Tool stack

### SharePoint lists

The database. Trips, Tasks, and Signups live in the VT Engage Alternative Breaks site. Participants can only read them.

### Power Apps canvas app

The frontend, built in Power Apps Studio. Participants browse tasks, join, withdraw, and mark work done here.

### Power Automate flow

The backend. The app sends each change to the flow, which checks it and saves it to the lists.
