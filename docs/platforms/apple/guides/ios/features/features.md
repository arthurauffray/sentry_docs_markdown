# Features


Learn about Sentry's Apple SDK features for iOS.


Sentry's Apple SDK for iOS enables automatic reporting of errors and exceptions, and identifies performance issues in your application. All features listed below are **enabled by default** unless otherwise noted.

> **Note:** The SDK builds a crash report that persists to disk. On iOS, crash reports are sent on the next app launch, not immediately after the crash, because iOS only allows async-safe code during crashes and network requests are not async-safe.

For a complete list of all available features, see the [main Features page](/features). This page highlights iOS-specific features and capabilities.

## Error Detection Features

iOS supports comprehensive error detection:

- Crash detection for all types of crashes and exceptions
- [App hang detection](/configuration/app-hangs/) for when the app becomes unresponsive
- [Watchdog termination tracking](/configuration/watchdog-terminations/) for abnormal process terminations
- [HTTP client errors](/configuration/http-client-errors) automatically captured

## Event Enrichment

- Events [enriched](/enriching-events/context) with device data, environment information, and app state
- [Breadcrumbs are automatically](/enriching-events/breadcrumbs/#automatic-breadcrumbs) captured for app lifecycle, touch events, system events, and network requests
- [Attachments](/enriching-events/attachments) for storing additional files with events
- [Source Context](/data-management/debug-files/source-context) shows code snippets around stack frames
- [Screenshot](/enriching-events/screenshots) capture when errors occur
- [View Hierarchy](/enriching-events/viewhierarchy) capture when errors occur

## Logs

[Logs capturing](/logs) is available and requires the `enableLogs` option to be enabled.

## Performance Features Available on iOS

iOS supports all [performance monitoring](/tracing/instrumentation) features:

- [App start tracking](/tracing/instrumentation/automatic-instrumentation/#prewarmed-app-start-tracing) for cold and warm app start times
- [Frame rate tracking](/product/dashboards/sentry-dashboards/mobile/mobile-vitals) for UI rendering performance and slow/frozen frame identification
- [User interaction tracking](/tracing/instrumentation/automatic-instrumentation/#user-interaction-tracing) that automatically creates transactions for UI interactions
- [Network request monitoring](/tracing/instrumentation/automatic-instrumentation/#network-tracking) for HTTP request performance
- [File I/O performance tracking](/tracing/instrumentation/automatic-instrumentation/#file-io-tracing) for file operations
- [Core Data performance tracking](/tracing/instrumentation/automatic-instrumentation/#core-data-tracing) for Core Data query performance

## Session Replay

[Session Replay](/session-replay) records user sessions for visual debugging, helping you understand what happened before, during, and after an error.

- Available on iOS 16+
- Requires SDK version 8.31.1 or later
- Enabled by setting `options.sessionReplay.sessionSampleRate` and/or `options.sessionReplay.onErrorSampleRate` to a value greater than `0`

> **Warning:** Session Replay is automatically disabled on iOS 26.0+ when built with Xcode 26.0+ to prevent potential PII leaks due to Apple's Liquid Glass rendering changes. See the [Session Replay troubleshooting guide](/session-replay/troubleshooting) for details.

## User Feedback UI

[User Feedback](/user-feedback) provides a built-in UI to collect user information when an error occurs. You must call the User Feedback API to display the UI.

- Requires calling the User Feedback API to show the UI

For configuration options and detailed documentation, see the [Configuration](/configuration) section.

## Other Features

- [MetricKit integration](/configuration/metric-kit) available on iOS 15+ (requires `enableMetricKit` option)
- [Release health](/product/releases/health) tracks crash-free users and sessions
- Swift Async/Await support for automatically stitching together stack traces of Swift concurrency code
