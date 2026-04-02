# Enriching Events


Add additional data to your events to make them easier to debug.


In addition to the data that the Sentry SDK automatically captures, you can add additional data to events to help you debug them.

## Adding Additional Event Data

There are many ways to enrich events with additional data:

### Identifying Users

You can add user information to events to help you identify the user that is experiencing an issue.
See [setUser](/apis/#setUser) to learn how to to set the user on Sentry events.

### Setting Tags

Tags are a way to add additional metadata to events. They can be used to filter events in the Sentry UI. See [Tags](/enriching-events/tags/) to learn more about tags, or [setTag](/apis/#setTag) & [setTags](/apis/#setTags) to learn how to set tags on Sentry events.

### Setting Context

Context is a way to add additional metadata to events.
While you cannot filter by contexts in the Sentry UI, context information is displayed in the event details.
See [setContext](/apis/#setContext) to learn how to set context data on Sentry events.

### Adding Breadcrumbs

Breadcrumbs are a way to add information about steps that happened prior to an event.
See [Breadcrumbs](/enriching-events/breadcrumbs/) to learn how to add breadcrumbs to Sentry events.

### Adding Attachments

Attachments are a way to add additional files to events.
See [Attachments](/enriching-events/attachments/) to learn how to add attachments to Sentry events.

### Event Processors

Event processors are a way to mutate events before they are sent to Sentry.
See [Event Processors](/enriching-events/event-processors) to learn how to use event processors.

## Adding Additional Event Data To Certain Events Only


  All APIs described above will attach data to all events for the current
  request.


  All APIs described above will attach data to all events for the current page.


If you only want to attach data to certain events, you can use [withScope](/enriching-events/scopes/#using-withscope) to create a new scope and attach data to that scope only.

## Custom Fingerprinting

All events have a fingerprint. Events with the same fingerprint are grouped together into an issue. If the default grouping for a specific type of event does not work for you, you can customize this by setting a custom fingerprint. See [Event Fingerprinting](/enriching-events/fingerprinting/) to learn how to set a custom fingerprint.

## Scopes

When an event is captured and sent to Sentry, SDKs will merge that event data with extra information from the current scope. SDKs will typically automatically manage the scopes for you in the framework integrations and you don't need to think about them. However, if you want to better understand how scopes work and how you can leverage them for your use case, you can [learn more about scopes](/enriching-events/scopes/).


## Request Isolation

Learn more about how to [isolate requests](/enriching-events/request-isolation/)
in order to ensure that set data does not leak between requests.


## Size Limitations

When sending context, _consider payload size limits_. Sentry does not recommend sending the entire application state and large data blobs in contexts. If you exceed the maximum payload size, Sentry will respond with HTTP error `413 Payload Too Large` and reject the event. When `keepalive: true` is used, the request may additionally stay pending forever.

The Sentry SDK will try its best to accommodate the data you send and trim large context payloads. Some SDKs can truncate parts of the event; for more details, see the [developer documentation on SDK data handling](https://develop.sentry.dev/sdk/expected-features/data-handling/).
