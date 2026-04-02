# Set Up Metrics


Metrics allow you to send, view and query counters, gauges and measurements from your Sentry-configured apps to track application health and drill down into related traces, logs, and errors.


With [Sentry Metrics](/product/explore/metrics/), you can send counters, gauges, and distributions from your applications to Sentry. Once in Sentry, these metrics can be viewed alongside relevant errors, and searched using their individual attributes.

> **Note:** This feature is currently in open beta. Please reach out on
>   [GitHub](https://github.com/getsentry/sentry/discussions/102275) if you have
>   feedback or questions. Features in beta are still in-progress and may have
>   bugs. We recognize the irony.

## Prerequisites

<!-- Platform-specific content: metrics/requirements -->


## Usage

<!-- Platform-specific content: metrics/usage -->


<!-- Platform-specific content: metrics/patterns -->


## Options

<!-- Platform-specific content: metrics/options -->


## Default Attributes

<!-- Platform-specific content: metrics/default-attributes -->


## Integrations


- [`elementTimingIntegration`](/configuration/integrations/elementtiming/) — Automatically collect render and load timing distribution metrics for key UI elements using the browser's Element Timing API.


## Related Features

- [Tracing](/tracing/) — Drill down from metrics
  into related traces to understand performance patterns.
- 
    [Logs](/logs/) — Combine metrics with logs
    for full observability into your application's behavior.
  
- [Error Monitoring](/usage/) — Use metrics
  alongside error tracking to understand the impact of issues.
