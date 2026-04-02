# Screenshots


Learn more about how to set up Sentry to take screenshots when an error occurs. The screenshot will be paired with the original event, giving you additional insight into issues.


Sentry makes it possible to automatically take a screenshot and include it as an [attachment](/enriching-events/attachments/) when a user experiences an error, an exception or a crash.

This feature is only available for SDKs with a user interface, like the ones for mobile and desktop applications. It's also limited by whether taking a screenshot is possible or not. For example, in some environments, like native iOS, taking a screenshot requires the UI thread, which often isn't available in the event of a crash. Another example where a screenshot might not be available is when the event happens before the screen starts to load. So inherently, this feature is a best effort solution.

## Enabling Screenshots

Because screenshots may contain [PII](/data-management/sensitive-data/), they are an opt-in feature. You can enable screenshots as shown below:

<!-- Platform-specific content: enriching-events/attach-screenshots -->


## Viewing Screenshots

Once you've clicked on the event ID of a specific issue, you'll be able to see an overview of all the attachments as well as associated events in the "Attachments" tab.

<!-- Image: Screenshots List Example -->
