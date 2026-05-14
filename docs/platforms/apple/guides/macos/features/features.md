# Features


Learn about Sentry's Apple SDK features for macOS.


Sentry's Apple SDK for macOS enables automatic reporting of errors and exceptions, and identifies performance issues in your application. The minimum supported macOS version is 10.14. All features listed below are **enabled by default** unless otherwise noted.

> **Note:** For macOS, a simple [manual setup](/platforms/apple/guides/macos/usage/#capturing-uncaught-exceptions) is required for the SDK to report uncaught exceptions.

> **Note:** The SDK builds a crash report that persists to disk. While it attempts to send the report right after the crash, it may not always work because the environment may be unstable at the time of the crash. If this is the case, the report will be sent upon application start.

For a complete list of all available features, see the [main Features page](/features). This page highlights macOS-specific features and capabilities.

## macOS-Specific Features

### MetricKit Integration

[MetricKit integration](/configuration/metric-kit) integrates with Apple's MetricKit framework for system-level performance metrics.

- Available on macOS 12+
- Enabled by default (requires `enableMetricKit` option)

### Profiling

[Profiling](/profiling) provides code-level performance profiling with multiple modes (requires configuration):

- Transaction-based profiling (deprecated)
- Continuous profiling
- UI Profiling (recommended)
- Launch profiling

## Error & Crash Detection

- Multiple types of errors are captured, including:
  - Mach exceptions
  - Fatal signals
  - Unhandled exceptions
  - C++ exceptions
  - Objective-C exceptions
  - Error messages of `fatalError`, `assert`, and `precondition`
  - Start-up crashes. The SDK init waits synchronously for up to 5 seconds to flush out events if the app crashes within 2 seconds after the SDK init.
- [App hang detection](/configuration/app-hangs/)
- [HTTP client errors](/configuration/http-client-errors) automatically captured

## Performance Monitoring

macOS supports comprehensive [performance monitoring](/tracing/instrumentation):

- [Network request monitoring](/tracing/instrumentation/automatic-instrumentation/#network-tracking) for HTTP request performance
- [File I/O performance tracking](/tracing/instrumentation/automatic-instrumentation/#file-io-tracing) for file operations
- [Core Data performance tracking](/tracing/instrumentation/automatic-instrumentation/#core-data-tracing) for Core Data query performance
- [Distributed tracing](/tracing/trace-propagation) across services

For macOS apps using UIKit (Mac Catalyst), the following features are also available:

- [App start tracking](/tracing/instrumentation/automatic-instrumentation/#prewarmed-app-start-tracing) for cold and warm app start times
- [Frame rate tracking](/product/dashboards/sentry-dashboards/mobile/mobile-vitals) for UI rendering performance
- [User interaction tracking](/tracing/instrumentation/automatic-instrumentation/#user-interaction-tracing) that automatically creates transactions for UI interactions
- [Automatic performance transactions](/tracing/instrumentation/automatic-instrumentation/#uiviewcontroller-tracing) for UIViewController rendering

## Session & User Tracking

- [Release health](/product/releases/health) tracks crash-free users and sessions
- Session tracking automatically tracks user sessions for release health metrics

## Event Enrichment

- Events [enriched](/enriching-events/context) with device data, environment information, and app state
- [Breadcrumbs are automatically](/enriching-events/breadcrumbs/#automatic-breadcrumbs) captured for:
  - Application lifecycle events (`didBecomeActive`, `didEnterBackground`)
  - System events (memory warnings, keyboard did show and did hide, screenshot taken)
  - Outgoing HTTP requests
- [Attachments](/enriching-events/attachments) enrich your event by storing additional files, such as config or log files
- [Source Context](/data-management/debug-files/source-context) shows snippets of code around the location of stack frames
- [User Feedback](/user-feedback) provides the ability to collect user information when an event occurs (programmatic API only, no UI on macOS)

## Other Features

- Swift Async/Await support for automatically stitching together stack traces of Swift concurrency code
- [Logs capturing](/logs) available (requires `enableLogs` option)
- Offline caching when a device is unable to connect; we send a report once we receive another event

## Experimental Features

For information about experimental features available on macOS, see the [Experimental Features](/features/experimental-features) page.

## macOS Limitations

macOS has some limitations compared to iOS:

- Session Replay not available
- User Feedback UI not available (programmatic API only)
- Screenshot capture not available (except Mac Catalyst)
- View Hierarchy capture not available (except Mac Catalyst)
- Watchdog terminations not available

For configuration options and detailed documentation, see the [Configuration](/configuration) section.
