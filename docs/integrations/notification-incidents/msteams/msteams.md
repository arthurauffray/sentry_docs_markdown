# Microsoft Teams


Learn more about Sentry's Microsoft Teams integration and how you can get alerts that let you triage issues directly in your Teams channels.


Microsoft Teams is a hub for teamwork in Office 365. Keep all your team's chats, meetings, files, and apps together in one place. Get alerts that let you assign, archive, and resolve issues right in your Teams channels with the Sentry integration for Microsoft Teams.

Set this integration up once per organization, then it's available for _all_ projects.

## Install

> **Note:** Sentry owner, manager, or admin permissions are required to install this integration.

1. Visit [the Microsoft Teams App Store](https://teams.microsoft.com/l/app/5adee720-30de-4006-a342-d454317db1d4)

2. Click "Open".

   <!-- Image: Microsoft Teams installation modal -->

3. Select the General channel for the Team you want for the integration. Click "Go".

   <!-- Image: Microsoft Teams installation modal with channel selection -->

> **Note:** If you click "Open" instead of selecting a channel, this will incorrectly install Sentry as a personal app.

3. You should see a welcome message in your selected channel within a few seconds. Click "Complete Setup".

   <!-- Image: Welcome to Microsoft Teams message -->

The integration should be installed at this point.

## Configure

Use Microsoft Teams for [alerts](/product/monitors-and-alerts/alerts/) regarding issues, environments, deployment, etc.

### Alert Rules

> **Note:** If Microsoft Teams is not appearing as an option in issue alert actions, re-install the integration using "Add to team".

Set up an alert rule by going to **Alerts** and clicking "Create Alert". From here, you can configure alerts to route notifications to your Microsoft Team's channels.

In [Alerts](/product/monitors-and-alerts/alerts/), select "Send a Microsoft Teams notification" in the actions dropdown and then select your team and channel:

<!-- Image: Microsoft Teams alert rule action -->

In [Monitors](/product/monitors-and-alerts/monitors/), select the Microsoft Teams option in the dropdown that corresponds to your team and then enter the username or channel:

<!-- Image: Microsoft Teams metric alert rule action -->

Once you receive a Microsoft Teams notification, you can use the "Resolve", "Archive", or "Assign" buttons to update the Issue in Sentry.

<!-- Image: Sentry issue status buttons in Microsoft Teams alert -->

The first time you try to interact with a notification, you will get a message from the Sentry bot asking you to link your identity. Click "Link Identities" to complete this step. Until you do this, you can't interact with messages.

<!-- Image: Link Microsoft Teams identity to Sentry -->
