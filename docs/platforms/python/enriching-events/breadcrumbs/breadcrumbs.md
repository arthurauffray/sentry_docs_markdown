# Breadcrumbs


Learn more about what Sentry uses to create a trail of events (breadcrumbs) that happened prior to an issue.


<!-- Platform-specific content: enriching-events/breadcrumbs-banner -->


Sentry uses _breadcrumbs_ to create a trail of events that happened prior to an issue. These events are very similar to traditional logs, but can record more rich structured data.

This page provides an overview of manual breadcrumb recording and customization. Learn more about the information that displays on the **Issue Details** page and how you can filter breadcrumbs to quickly resolve issues in [Using Breadcrumbs](/product/error-monitoring/breadcrumbs).

> **Learn about SDK usage:** Developers who want to modify the breadcrumbs interface can learn more in our [developer documentation about the Breadcrumbs Interface](https://develop.sentry.dev/sdk/foundations/transport/event-payloads/breadcrumbs/).

## Manual Breadcrumbs

You can manually add breadcrumbs whenever something interesting happens. For example, you might manually record a breadcrumb if the user authenticates or another state change occurs.

Manually record a breadcrumb:

<!-- Platform-specific content: enriching-events/breadcrumbs/breadcrumbs-example -->


The available breadcrumb keys are `type`, `category`, `message`, `level`, `timestamp` (which defaults to the system's wall-clock time), and `data`, which is the place to put any additional information you'd like the breadcrumb to include. Using keys other than these six won't cause an error, but will result in the data being dropped when the event is processed by Sentry.

## Automatic Breadcrumbs

<!-- Platform-specific content: enriching-events/breadcrumbs/automatic-breadcrumbs -->


## Customize Breadcrumbs

SDKs allow you to customize breadcrumbs through the `before-breadcrumb` hook.

This hook is passed an already assembled breadcrumb and [a `hint` object](/configuration/filtering/#using-hints) containing extra metadata. The function can modify the breadcrumb or decide to discard it entirely by returning `None`:

<!-- Platform-specific content: enriching-events/breadcrumbs/before-breadcrumb -->


For information about what can be done with the hint, see [Filtering Events](/configuration/filtering/#using-hints).
