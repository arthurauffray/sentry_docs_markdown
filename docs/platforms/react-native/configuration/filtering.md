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


The beforeSend callback in the React Native SDK only filters events generated from the JavaScript layer. Native events (from Android, iOS, or other native code) are not filtered.

Note also that breadcrumbs can be filtered, as discussed in [our Breadcrumbs documentation](/product/error-monitoring/breadcrumbs/).

#### Event Hints

The `before-send` callback is passed both the `event` and a second argument, `hint`, that holds one or more hints.

Typically, a `hint` holds the original exception so that additional data can be extracted or grouping is affected. In this example, the fingerprint is forced to a common value if an exception of a certain type has been caught:

<!-- Platform-specific content: configuration/before-send-hint -->


When the SDK creates an event or breadcrumb for transmission, that transmission is typically created from some sort of source object. For instance, an error event is typically created from a log record or exception instance. For better customization, SDKs send these objects to certain callbacks (`before-send`, `before-breadcrumb` or the event processor system in the SDK).

### Using Hints

Hints are available in two places:

1. `before-send` / `before-breadcrumb`
2. `eventProcessors`

Event and breadcrumb `hints` are objects containing various information used to put together an event or a breadcrumb. Typically `hints` hold the original exception so that additional data can be extracted or grouping can be affected.

For events, hints contain properties such as `event_id`, `originalException`, `syntheticException` (used internally to generate cleaner stack trace), and any other arbitrary `data` that you attach.

For breadcrumbs, the use of `hints` is implementation dependent. For XHR requests, the hint contains the xhr object itself; for user interactions the hint contains the DOM element and event name and so forth.


In this example, the fingerprint is forced to a common value if an exception of a certain type has been caught:


#### Hints for Events

`originalException`

The original exception that caused the Sentry SDK to create the event. This is useful for changing how the Sentry SDK groups events or to extract additional information.

`syntheticException`

When a string or a non-error object is raised, Sentry creates a synthetic exception so you can get a basic stack trace. This exception is stored here for further data extraction.

#### Hints for Breadcrumbs

<!-- Platform-specific content: configuration/breadcrumb-hints -->


### Using `ignore-errors`

You can use the `ignore-errors` option to filter out errors that match a certain pattern. This option receives a list of strings and regular expressions to match against the error message. When using strings, partial matches will be filtered out, so if you need to filter by exact match, use regex patterns instead.

<!-- Platform-specific content: configuration/ignore-errors -->


## Filtering Transaction Events

To prevent certain transactions from being reported to Sentry, use the `traces-sampler` or `before-send-transaction` configuration option, which allows you to provide a function to evaluate the current transaction and drop it if it's not one you want.

### Using `traces-sampler`

**Note:** The `traces-sampler` and `traces-sample-rate` config options are mutually exclusive. If you define a `traces-sampler` to filter out certain transactions, you must also handle the case of non-filtered transactions by returning the rate at which you'd like them sampled.

In its simplest form, used just for filtering the transaction, it looks like this:

<!-- Platform-specific content: performance/traces-sampler-as-filter -->


It also allows you to sample different transactions at different rates.

If the transaction currently being processed has a parent transaction (from an upstream service calling this service), the parent (upstream) sampling decision will always be included in the sampling context data, so that your `traces-sampler` can choose whether and when to inherit that decision. In most cases, inheritance is the right choice, to avoid breaking distributed traces. A broken trace will not include all your services. See [Inheriting the parent sampling decision](/configuration/sampling/#inheritance) to learn more.

Learn more about [configuring the sample rate](/configuration/sampling/).

### Using `before-send-transaction`

<!-- Platform-specific content: configuration/before-send-transaction -->


### Using `ignore-transactions`

You can use the `ignore-transactions` option to filter out transactions that match a certain pattern. This option receives a list of strings and regular expressions to match against the transaction name. When using strings, partial matches will be filtered out, so if you need to filter by exact match, use regex patterns instead.

<!-- Platform-specific content: configuration/ignore-transactions -->
