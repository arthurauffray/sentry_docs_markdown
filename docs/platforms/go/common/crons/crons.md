# Set Up Crons


Learn how to set up Crons with the Go SDK to monitor the uptime and performance of any scheduled, recurring job in your application.


Once implemented, it'll allow you to get alerts and metrics to help you solve errors, detect timeouts, and prevent disruptions to your service.

## Requirements

<!-- Platform-specific content: crons/requirements -->


<!-- Platform-specific content: crons/setup -->


## Connecting Errors to Cron Monitors

To link any exceptions captured during your job's lifecycle, use [Sentry's context](/enriching-events/context/) with your monitor slug.

<!-- Platform-specific content: crons/connect-errors -->


## Alerts

When your recurring job fails to check in (missed), runs beyond its configured maximum runtime (failed), or manually reports a failure, Sentry will create an error event with a tag to your monitor.

To receive alerts about these events:

1. Navigate to **Alerts** in the sidebar.
2. Create a new alert and select "Issues" under "Errors" as the alert type.
3. Configure your alert and define a filter match to use: `The event's tags match {key} {match} {value}`.

Example: `The event's tags match monitor.slug equals my-monitor-slug-here`

<!-- Image: Cron completed alert filter -->


Learn more in [Issue Alert Configuration](/product/alerts/create-alerts/issue-alert-config/).

## Rate Limits

To prevent abuse and resource overuse, Crons limits check-ins to **6 per minute for each monitor environment**.

For example, if you have a monitor called "database-backup" with two environments:

- `database-backup` in environment `production` can send up to 6 check-ins per minute
- `database-backup` in environment `staging` can also send up to 6 check-ins per minute
- Combined, they can send up to 12 check-ins per minute

You can verify if any check-ins are being dropped by visiting the [Usage Stats](/product/stats/#usage-stats) page. To avoid dropped check-ins, ensure your monitors don't exceed the rate limit.
