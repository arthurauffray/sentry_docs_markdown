# Features


Learn about Sentry's Apple SDK features for visionOS.


Sentry's Apple SDK for visionOS enables automatic reporting of errors and exceptions, and identifies performance issues in your application. All features listed below are **enabled by default** unless otherwise noted.

> **Experimental Support:** The support for [visionOS](https://developer.apple.com/visionos/) is currently experimental, which means it may have bugs. We recognize the irony.

> **Note:** The SDK builds a crash report that persists to disk. While it attempts to send the report right after the crash, it may not always work because the environment may be unstable at the time of the crash. If this is the case, the report will be sent upon application start.

For a complete list of all available features, see the [main Features page](/features). This page highlights visionOS-specific features and limitations.

## visionOS Limitations

visionOS has some limitations compared to iOS:

- Session Replay not available
- User Feedback UI not available
- Profiling not available
- MetricKit integration not available

## Available Features on visionOS

### Performance Monitoring

visionOS supports comprehensive [performance monitoring](/tracing/instrumentation):

- [App start tracking](/tracing/instrumentation/automatic-instrumentation/#prewarmed-app-start-tracing) for cold and warm app start times
- [Frame rate tracking](/product/dashboards/sentry-dashboards/mobile/mobile-vitals) for UI rendering performance and slow/frozen frame identification
- [User interaction tracking](/tracing/instrumentation/automatic-instrumentation/#user-interaction-tracing) that automatically creates transactions for UI interactions
- [Network request monitoring](/tracing/instrumentation/automatic-instrumentation/#network-tracking) for HTTP request performance
- [File I/O performance tracking](/tracing/instrumentation/automatic-instrumentation/#file-io-tracing) for file operations
- [Core Data performance tracking](/tracing/instrumentation/automatic-instrumentation/#core-data-tracing) for Core Data query performance

### Error Detection

visionOS supports comprehensive error detection:

- Crash detection for all types of crashes and exceptions
- [App hang detection](/configuration/app-hangs/) for when the app becomes unresponsive
- [Watchdog termination tracking](/configuration/watchdog-terminations/) for out-of-memory terminations
- [HTTP client errors](/configuration/http-client-errors) automatically captured

### Event Enrichment

- [Breadcrumbs automatically](/enriching-events/breadcrumbs/#automatic-breadcrumbs) captured for app lifecycle, system events, and network requests
- Events [enriched](/enriching-events/context) with device and environment data
- [Attachments](/enriching-events/attachments) for storing additional files with events
- [Source Context](/data-management/debug-files/source-context) shows code snippets around stack frames
- [View Hierarchy](/platforms/apple/guides/ios/enriching-events/viewhierarchy/) capture when errors occur
- [Screenshot](/platforms/apple/guides/ios/enriching-events/screenshots/) capture when errors occur

### Other Features

- Session tracking for release health metrics
- [Release health](/product/releases/health) tracks crash-free users and sessions
- Offline caching when a device is unable to connect; we send a report once we receive another event
- Swift Async/Await support for automatically stitching together stack traces of Swift concurrency code
- [Logs capturing](/logs) available (requires `enableLogs` option)
- [User Feedback](/user-feedback) via programmatic API (no UI available)

## Experimental Features

For information about experimental features that may be available on visionOS, see the [Experimental Features](/features/experimental-features) page.

For configuration options and detailed documentation, see the [Configuration](/configuration) section.
