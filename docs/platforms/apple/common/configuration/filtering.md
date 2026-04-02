# Filtering


Learn more about how to configure your SDK to filter events reported to Sentry.


When you add Sentry to your app, you get a lot of valuable information about errors and performance. And lots of information is good -- as long as it's the right information, at a reasonable volume.

The Sentry SDKs have several configuration options to help you filter out events.

We also offer [Inbound Filters](/concepts/data-management/filtering/) to filter events in sentry.io. We recommend filtering at the client level though, because it removes the overhead of sending events you don't actually want. Learn more about the [fields available in an event](https://develop.sentry.dev/sdk/foundations/transport/event-payloads/).

## Filtering Error Events

Configure your SDK to filter error events by using the `before-send` callback method and configuring, enabling, or disabling integrations.

### Using `before-send`

All Sentry SDKs support the `before-send` callback method. Because it's called immediately before the event is sent to the server, this is your last chance to decide not to send data or to edit it. `before-send` receives the event object as a parameter, which you can use to either modify the event’s data or drop it completely by returning `null`, based on custom logic and the data available on the event.

<!-- Platform-specific content: configuration/before-send/ -->


Note also that breadcrumbs can be filtered, as discussed in [our Breadcrumbs documentation](/product/error-monitoring/breadcrumbs/).


## Filtering Spans

To prevent certain spans from being reported to Sentry, use the `before-send-span` configuration option, which allows you to provide a function to evaluate the current span and drop it if it's not one you want.
This API is available from Cocoa SDK version 8.30.0 and above.

<!-- Platform-specific content: configuration/before-send-span -->
