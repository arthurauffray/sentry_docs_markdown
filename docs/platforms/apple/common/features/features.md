# Features


Here's a list of Sentry's Apple SDK features.


Sentry's Apple SDK enables automatic reporting of errors and exceptions, and identifies performance issues in your application.

> **Note:** The SDK builds a crash report that persists to disk. While it attempts to send the report right after the crash, it may not always work because the environment may be unstable at the time of the crash. If this is the case, the report will be sent upon application start.

All features listed below are **enabled by default** unless otherwise noted. Some features have platform-specific limitations or version requirements, which are indicated where applicable.

## Error & Crash Detection

- Multiple types of errors are captured, including:
  - Mach exceptions
  - Fatal signals
  - Unhandled exceptions
  - C++ exceptions
  - Objective-C exceptions
  - Error messages of `fatalError`, `assert`, and `precondition`
  - Start-up crashes. The SDK init waits synchronously for up to 5 seconds to flush out events if the app crashes within 2 seconds after the SDK init.
- [App Hang Detection](/configuration/app-hangs/)
  - On iOS and tvOS: Differentiates between fully-blocking and non-fully-blocking app hangs, and measures app hang duration (AppHangsV2, enabled by default since SDK version 9.0.0)
- [Watchdog Terminations](/configuration/watchdog-terminations/) (only available on iOS, tvOS, and visionOS)
- [HTTP Client Errors](/configuration/http-client-errors)

## Performance Monitoring

- Automatic [Performance Tracking](/tracing/instrumentation) for:
  - Rendering of UIViewControllers
  - Performance of HTTP requests
  - Distributed tracing
  - [Dashboards for Mobile Vitals](/product/dashboards/sentry-dashboards/mobile/mobile-vitals)
    - Cold and warm start
    - Slow and frozen frames
    - [Prewarmed App Start Tracing](/tracing/instrumentation/automatic-instrumentation/#prewarmed-app-start-tracing)
  - Performance of [File I/O](/tracing/instrumentation/automatic-instrumentation/#file-io-tracing) operations
  - Performance of [Core Data](/tracing/instrumentation/automatic-instrumentation/#core-data-tracing) queries
  - [User Interaction](/tracing/instrumentation/automatic-instrumentation/#user-interaction-tracing) transactions for UI clicks
  - Frame rate tracking for UI performance (only available on iOS, tvOS, and visionOS)
  - App start time measurement for cold and warm starts (only available on iOS, tvOS, and visionOS)
- [Profiling](/profiling) (requires configuration, only available on iOS and macOS)
  - Transaction-based profiling (deprecated)
  - Continuous profiling
  - UI Profiling (recommended)
  - Launch profiling
- Swift Async/Await support for stitching together stack traces of Swift concurrency code

## Session & User Tracking

- [Release health](/product/releases/health) tracks crash-free users and sessions
- Session tracking automatically tracks user sessions for release health metrics
- [Session Replay](/session-replay) (only available on iOS 16+ and tvOS 16+)
  - Requires SDK version 8.31.1 or later
  - tvOS is not officially supported

## Event Enrichment

- Events [enriched](/enriching-events/context) with device data, environment information, and app state
- [Breadcrumbs are automatically](/enriching-events/breadcrumbs/#automatic-breadcrumbs) captured for:
  - Application lifecycle events (`didBecomeActive`, `didEnterBackground`, `viewDidAppear`)
  - Touch events
  - System events (battery level or state changed, memory warnings, device orientation changed, keyboard did show and did hide, screenshot taken, time zone changed or significant time change)
  - Outgoing HTTP requests
- [Attachments](/enriching-events/attachments) enrich your event by storing additional files, such as config or log files
- [Source Context](/data-management/debug-files/source-context) shows snippets of code around the location of stack frames
- [View Hierarchy](/guides/ios/enriching-events/viewhierarchy/) and [Screenshot](/guides/ios/enriching-events/screenshots/) attachments for errors (only available on iOS and tvOS)
- [User Feedback](/user-feedback) provides the ability to collect user information when an event occurs (User Feedback UI only available on iOS 13+)

## Platform-Specific Features

- [MetricKit](/configuration/metric-kit) integration (only available on iOS 15+ and macOS 12+, requires enabling `enableMetricKit` option)
- Logs capturing (requires [`enableLogs`](/configuration/options#enableLogs) option, only available on iOS, tvOS, visionOS, and macOS)

## Data Management

- Offline caching when a device is unable to connect; we send a report once we receive another event
- Event persistence: crash reports persist to disk and are sent upon application start if not sent immediately after a crash

## Experimental Features

For information about experimental features, see the [Experimental Features](/features/experimental-features) page.

## Platform-Specific Documentation

For platform-specific feature details and limitations, see:
- [iOS Features](/guides/ios/features)
- [macOS Features](/guides/macos/features)
- [tvOS Features](/guides/tvos/features)
- [watchOS Features](/guides/watchos/features)
- [visionOS Features](/guides/visionos/features)
