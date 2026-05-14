# Apple Native Options


Configure the embedded Sentry Cocoa SDK when using .NET for iOS, macOS, or Mac Catalyst.


When you use the .NET for Apple platforms integration, Sentry embeds the [Sentry Cocoa SDK](/platforms/apple/) to provide native crash reporting and other platform-specific features. The `options.Native` property exposes configuration for this embedded SDK.

```csharp
SentrySdk.Init(options =>
{
    options.Dsn = "YOUR_DSN_HERE";

    // Native Cocoa SDK options:
    options.Native.EnableAppHangTracking = true;
    options.Native.AttachScreenshot = true;
});
```

These options are also available in [MAUI](/platforms/dotnet/guides/maui/) when targeting iOS or Mac Catalyst.

## Screenshots


Automatically attaches a screenshot when the native Cocoa SDK captures an exception. Disabled by default.

See [Attach Screenshot](/platforms/apple/guides/ios/configuration/options/#attachScreenshot).


## App Hangs


Detects [App Hangs](/platforms/apple/configuration/app-hangs/), which are periods where the main thread is unresponsive for longer than `AppHangTimeoutInterval`. Disabled by default.


The minimum duration the main thread must be unresponsive before it's classified as an App Hang. Avoid values below 100ms, which may generate excessive events. Default is 2 seconds.

Requires `EnableAppHangTracking` to be `true`.

See [App Hangs](/platforms/apple/configuration/app-hangs/).


## Breadcrumbs


Automatically adds breadcrumbs for various system events (network changes, low memory warnings, etc.). Enabled by default.

See [Automatic Breadcrumbs](/platforms/apple/enriching-events/breadcrumbs/#automatic-breadcrumbs).


## Performance


Automatically tracks performance for `UIViewController` subclasses, HTTP requests, app start time, and slow/frozen frames. Enabled by default.

Requires performance monitoring to be configured (i.e. `TracesSampleRate` or `TracesSampler`).

See [Automatic Instrumentation](/platforms/apple/performance/instrumentation/automatic-instrumentation/).


Tracks performance of Core Data operations. Requires performance monitoring to be enabled.

See [Core Data Tracing](/platforms/apple/performance/instrumentation/automatic-instrumentation/#core-data-tracing).


Tracks performance of file IO reads and writes via `NSData`. Requires `EnableAutoPerformanceTracing` and `EnableSwizzling` to be enabled.

See [File I/O Tracing](/platforms/apple/performance/instrumentation/automatic-instrumentation/#file-io-tracing).


Tracks performance of HTTP requests and adds breadcrumbs for network activity. Requires `EnableAutoPerformanceTracing` and `EnableSwizzling` to be enabled.

See [Network Tracking](/platforms/apple/performance/instrumentation/automatic-instrumentation/#network-tracking).


Adds breadcrumbs for each network request. Requires `EnableAutoPerformanceTracing` and `EnableSwizzling` to be enabled.


Automatically creates transactions for `UIViewController` subclasses.

See [UIViewController Tracing](/platforms/apple/performance/instrumentation/automatic-instrumentation/#uiviewcontroller-tracing).


Creates transactions for UI events such as button taps and switch toggles. Disabled by default.

See [User Interaction Tracing](/platforms/apple/performance/instrumentation/automatic-instrumentation/#user-interaction-tracing).


How long an idle transaction waits for new child spans after all existing spans finish. Only applies to UI event transactions.


Enables tracing features on the embedded Cocoa SDK directly. When disabled, the .NET SDK still handles traces for managed code.


## Swizzling


Controls whether the SDK uses [method swizzling](/platforms/apple/configuration/swizzling/) to instrument the app automatically. When disabled, the following features are also disabled:

- Breadcrumbs for touch events and navigation
- Automatic instrumentation for `UIViewController`, HTTP requests, and file IO
- Automatic injection of the `sentry-trace` header for distributed tracing


## Profiling

Call `AddProfilingIntegration()` on `SentryOptions.Native` to enable native profiling on Apple platforms. This is automatically added by the SDK, but you can call it explicitly if needed.

```csharp
SentrySdk.Init(options =>
{
    options.Dsn = "YOUR_DSN_HERE";
    options.Native.AddProfilingIntegration();
});
```

## Error Handling


Suppresses native `SIGABRT` errors from being captured by the Cocoa SDK.

When managed code results in a `NullReferenceException`, this also causes a `SIGABRT`. Without suppression, Sentry may capture duplicate events — one from managed code and one from the native SDK. Enabling this option prevents the native duplicate, but also suppresses genuine native `SIGABRT` crashes.


Suppresses native `EXC_BAD_ACCESS` errors from being captured by the Cocoa SDK.

`NullReferenceException` in managed code also triggers `EXC_BAD_ACCESS`. Enabling this option prevents native duplicates but may also suppress genuine native memory access errors.


## Networking


Sets a custom delegate on the `NSURLSession` used for data transfer by the native Cocoa SDK.


## Stack Traces

Use this method to control which iOS modules are considered "in-app" in stack traces. Note that this uses iOS module names, not .NET namespaces.


Includes frames matching the given iOS module prefix as "in-app" in stack traces.

```csharp
options.Native.AddInAppInclude("MyApp");
```

See [In-App Include](/platforms/apple/configuration/options/#inAppInclude).


## Session Replay

Session Replay for Apple platforms is currently experimental and must be opted into.


Sample rate for all sessions, between `0.0` and `1.0`. Set to `0.0` or leave as `null` to disable session replay for regular sessions.


Sample rate for buffered replays that are triggered when an error occurs. The SDK keeps the previous minute of activity and continues until the session ends when an error is sampled.


Masks all text content in session replay recordings to protect user privacy. Enabled by default.


Masks all images in session replay recordings to protect user privacy. Enabled by default.


Captures session replay on a background thread to avoid interfering with the main thread and reduce potential frame drops. This is a recommended setting; disable only if you encounter specific issues.


Enables faster view rendering at the cost of some visual fidelity. Disabled by default.


Due to potential masking issues,  session replay is disabled on iOS 26+ with Liquid Glass. If you [understand these issues](/platforms/apple/guides/ios/session-replay/troubleshooting/#why-is-session-replay-not-running-on-ios-260) and want to force Session Replay to be enabled anyway, you can use this setting to enable it.

> **Warning:** Enabling this option on iOS 26+ may result in PII (text and images) not being masked as expected.

See [sentry-cocoa#6389](https://github.com/getsentry/sentry-cocoa/issues/6389) for details.
