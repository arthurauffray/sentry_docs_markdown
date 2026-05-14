# Options


Learn more about how the SDK can be configured via options. These are being passed to the init function and therefore set when the SDK is first initialized.


<!-- Platform-specific content: configuration/config-intro -->


## Core Options


Options that can be read from an environment variable (`SENTRY_DSN`, `SENTRY_ENVIRONMENT`, `SENTRY_RELEASE`) are read automatically.


The DSN tells the SDK where to send the events. If this value is not provided, the SDK will try to read it from the `SENTRY_DSN` environment variable on macOS. On iOS, tvOS, watchOS, and visionOS, the environment variable fallback does not apply. If neither is set, the SDK will not send any events.

Learn more about [DSN utilization](/product/sentry-basics/dsn-explainer/#dsn-utilization).


Controls whether the SDK should send events to Sentry. When set to `false`, the SDK will not send any events to Sentry.

Note that setting this to `false` doesn't prevent all overhead from Sentry instrumentation. To disable Sentry completely, you may need to conditionally call `SentrySDK.start` based on your environment.


Turns debug mode on or off. If debug is enabled, SDK will attempt to print out useful debugging information if something goes wrong with sending the event. It's generally not recommended to turn it on in production, though this will not cause any safety concerns.


Enabling `debug` mode makes the SDK generate as much diagnostic data as possible. However, if you'd prefer to lower the verbosity of the Sentry SDK diagnostics logs, configure this option to set the appropriate level:

- `debug`: **default** The most verbose mode
- `info`: Informational messages
- `warning`: Warning that something might not be right
- `error`: Only SDK internal errors are printed
- `fatal`: Only critical errors are printed


Sets the release. Some SDKs will try to automatically configure a release out of the box but it's a better idea to manually set it to guarantee that the release is in sync with your deploy integrations or source map uploads. Release names are strings, but some formats are detected by Sentry and might be rendered differently. Learn more about how to send release data so Sentry can tell you about regressions between releases and identify the potential source in [the releases documentation](/product/releases/) or the sandbox.


Sets the distribution of the application. Distributions are used to disambiguate build or deployment variants of the same release of an application. For example, the dist can be the build number of an Xcode build or the version code of an Android build. The dist has a max length of 64 characters.


Sets the environment. This string is freeform and defaults to `production`. A release can be associated with more than one environment to separate them in the UI (think `staging` vs `prod` or similar).

By default the SDK will try to read this value from the `SENTRY_ENVIRONMENT` environment variable (except for the browser SDK where this is not applicable).


Configures the sample rate for error events, in the range of `0.0` to `1.0`. If set to `0.1`, only 10% of error events will be sent. Events are picked randomly.


This variable controls the total amount of breadcrumbs that should be captured. You can set this to any number. However, you should be aware that Sentry has a [maximum payload size](https://develop.sentry.dev/sdk/data-model/envelopes/#size-limits) and any events exceeding that payload size will be dropped.


The maximum number of [envelopes](https://develop.sentry.dev/sdk/data-model/envelopes/) to keep in cache. The SDKs use envelopes to send data, such as events, attachments, user feedback, and sessions to sentry.io. An envelope can contain multiple items, such as an event with a session and two attachments. Depending on the usage of the SDK, the size of an envelope can differ. If the number of envelopes in the local cache exceeds `max-cache-items`, the SDK deletes the oldest envelope and migrates the sessions to the next envelope to maintain the integrity of your release health stats.


When enabled, stack traces are automatically attached to all messages logged. Stack traces are always attached to exceptions; however, when this option is set, stack traces are also sent with messages. This option, for instance, means that stack traces appear next to all log messages.

Grouping in Sentry is different for events with stack traces and without. As a result, you will get new groups as you enable or disable this flag for certain events.


When enabled, all threads are attached with full stack traces to all captured events. This requires briefly suspending all threads to collect their stack traces. When disabled (the default), only the current thread gets a stack trace.

This option also requires `attachStacktrace` to be enabled for it to have any effect.

You can also override this option on a per-call basis by passing the `attachAllThreads` parameter to `SentrySDK.capture(event:)`, `SentrySDK.capture(error:)`, `SentrySDK.capture(exception:)`, or `SentrySDK.capture(message:)`.


When enabled, the SDK reports SIGTERM signals to Sentry.

It's crucial for developers to understand that the OS sends a SIGTERM to their app as a prelude to a graceful shutdown, before resorting to a SIGKILL. This SIGKILL, which your app can't catch or ignore, is a direct order to terminate your app's process immediately. Developers should be aware that their app can receive a SIGTERM in various scenarios, such as  CPU or disk overuse, watchdog terminations, or when the OS updates your app.


When enabled, the SDK sends crashes to Sentry. If disabled, the SDK will not capture or report crash events.

Note that disabling this option will also disable [watchdog termination tracking](/configuration/watchdog-terminations/), as it prevents false positive watchdog termination reporting for every crash.


When enabled, the SDK captures uncaught NSExceptions. As this feature uses swizzling, disabling `enableSwizzling` also disables this feature.

This option registers the `NSApplicationCrashOnExceptions` UserDefault, so your macOS application crashes when an uncaught exception occurs. As the Cocoa Frameworks are generally not exception-safe on macOS, we recommend this approach because the application could otherwise end up in a corrupted state.

**Warning:** Don't use this in combination with `SentryCrashExceptionApplication`. Having both enabled can lead to duplicated reports.

Learn more in the [capturing uncaught exceptions](/usage/#capturing-uncaught-exceptions) documentation.


Controls the flush duration when calling `SentrySDK.close()`. This determines how long the SDK will wait for pending events to be sent before shutting down.


If this flag is enabled, certain personally identifiable information [(PII)](/data-management/data-collected/) is added by active integrations.

> **Note:** If you are using Sentry in your mobile app, read our [frequently asked questions about mobile data privacy](/security-legal-pii/security/mobile-privacy/) to assist with Apple App Store and Google Play app privacy details.

If you enable this option, be sure to manually remove what you don't want to send using our features for managing [_Sensitive Data_](../../data-management/sensitive-data/).


When set to `true`, the SDK will send session events to Sentry. This is supported in all browser SDKs, emitting one session per pageload and page navigation to Sentry. In mobile SDKs, when the app goes to the background for longer than 30 seconds, sessions are ended.


The interval, measured in milliseconds, to end a session after the app goes to the background. When the app goes to the background and remains there for longer than this interval, the current session is ended.

Learn more about session tracking in the [releases documentation](/configuration/releases/#sessions).


A list of string prefixes of framework names that belong to the app. By default, this contains `CFBundleExecutable` to mark the app's main executable as "in-app".

Sentry differentiates stack frames that are directly related to your application ("in application") from stack frames that come from other packages such as the standard library, frameworks, or other dependencies. The difference is visible in [sentry.io](https://sentry.io), where only the "in application" frames are displayed by default.

This property is read-only. Use the `add(inAppInclude:)` method to append additional framework name prefixes:

```swift
SentrySDK.start { options in
    options.dsn = "YOUR_DSN_HERE"
    options.add(inAppInclude: "MyFramework")
}
```

```objc
[SentrySDK startWithConfigureOptions:^(SentryOptions *options) {
    options.dsn = @"YOUR_DSN_HERE";
    [options addInAppInclude:@"MyFramework"];
}];
```


A list of string prefixes of module names that do not belong to the app, but rather to third-party packages. Modules considered not part of the app will be hidden from stack traces by default.

This option can be overridden using `inAppInclude`.


A block that configures the initial scope when starting the SDK.


```swift
import Sentry

SentrySDK.start { options in
    options.dsn = "YOUR_DSN_HERE"
    options.initialScope = { scope in
        scope.setTag(value: "my value", key: "my-tag")
        return scope
    }
}
```

```objc
@import Sentry;

[SentrySDK startWithConfigureOptions:^(SentryOptions *options) {
    options.dsn = @"YOUR_DSN_HERE";
    options.initialScope = ^(SentryScope *scope) {
        [scope setTagValue:@"my value" forKey:@"my-tag"];
        return scope;
    };
}];
```


Takes a screenshot of the application when an error happens and includes it as an attachment.
Learn more about enriching events with screenshots in our [Screenshots documentation](/enriching-events/screenshots/).


Renders a JSON representation of the entire view hierarchy of the application when an error happens and includes it as an attachment.
Learn more about enriching events with the view hierarchy in our [View Hierarchy documentation](/enriching-events/viewhierarchy/).


The idle time, measured in seconds, to wait until a [user interaction transaction](/tracing/instrumentation/automatic-instrumentation/#user-interaction-tracing) will be automatically finished. The transaction will use the end timestamp of the last finished span as the end time for the transaction.


When enabled, the SDK tracks performance for the UIViewController subclasses.

This feature is not available in `DebugWithoutUIKit` and `ReleaseWithoutUIKit` configurations, even when targeting iOS or tvOS platforms. Learn more in the [UIViewController Tracing](/tracing/instrumentation/automatic-instrumentation/#uiviewcontroller-tracing) documentation.


When enabled, the SDK reports non-fully-blocking app hangs. Non-fully-blocking app hangs occur when the app appears stuck to the user but can still render a few frames. Fully-blocking app hangs are when the main thread is stuck completely and the app can't render a single frame.

Learn more in the [App Hangs](/configuration/app-hangs/) documentation.


A closure that configures the User Feedback widget. The closure receives a `SentryUserFeedbackConfiguration` object that you can use to customize the feedback form's appearance and behavior.

```swift
options.configureUserFeedback = { config in
    config.animations = false
    config.configureForm = { form in
        form.useSentryUser = true
        form.showBranding = false
    }
}
```

Learn more in the [User Feedback documentation](/user-feedback/).


Set this boolean to `false` to disable sending of client reports. Client reports are a protocol feature that let clients send status reports about themselves to Sentry. They are currently mainly used to emit outcomes for events that were never sent.


When enabled, the SDK adds breadcrumbs for each network request. This feature uses swizzling, so disabling [`enableSwizzling`](/configuration/swizzling/) also disables this feature.

If you want to enable or disable network tracking for performance monitoring, use [`enableNetworkTracking`](/configuration/options/#enableNetworkTracking) instead.


Once enabled, this feature automatically captures HTTP client errors, like bad response codes, as error events and reports them to Sentry.

This feature is enabled by default starting with SDK version 8.0.0. Learn more in the [HTTP Client Errors](/configuration/http-client-errors/) documentation.


The SDK will only capture HTTP Client errors if the HTTP Response status code is within the defined range.

Learn more in the [HTTP Client Errors](/configuration/http-client-errors/) documentation.


An array of hosts or regexes that determines if HTTP Client errors will be automatically captured. This array can contain instances of `NSString` which should match the URL (using `contains`), and instances of `NSRegularExpression`, which will be used to check the whole URL.

The default value automatically captures HTTP Client errors of all outgoing requests. Learn more in the [HTTP Client Errors](/configuration/http-client-errors/) documentation.


When enabled, the SDK extracts the GraphQL operation name from HTTP requests that have `Content-Type: application/json` and contain a JSON body with an `operationName` field. The operation name is then attached to HTTP breadcrumbs and failed request events.

Learn more in the [GraphQL Operation Tracking](/configuration/graphql-operation-tracking/) documentation.


When enabled, the SDK sends logs to Sentry. You must explicitly set this option to `true` to enable log capturing.

Learn more about structured logging in the [logs documentation](/logs/).


When enabled, the SDK tracks watchdog terminations based on heuristics. This feature is available for iOS, tvOS, and Mac Catalyst. It only works if the application was in the foreground, and it doesn't track watchdog terminations for unit tests.

Learn more in the [Watchdog Terminations](/configuration/watchdog-terminations/) documentation.


## Integration Configuration

For many platform SDKs integrations can be configured alongside it. On some platforms that happen as part of the `init()` call, in some others, different patterns apply.


**Removed in version 9.0.0** - Integrations are now automatically managed by the SDK. Use specific configuration options to control SDK features instead.

In some SDKs, the integrations are configured through this parameter on library initialization. For more information, please see our documentation for a specific integration.


**Removed in version 9.0.0** - Integrations are now automatically managed by the SDK.

This can be used to disable integrations that are added by default. When set to `false`, no default integrations are added.


This can be used to disable integrations that are enabled by default if the SDK detects that the corresponding framework or library is installed. When set to `false`, none of these integrations will be enabled by default, even if the corresponding framework/library is detected.


## Hooks

These options can be used to hook the SDK in various ways to customize the reporting of events.


This function is called with an SDK-specific message or error event object, and can return a modified event object, or `null` to skip reporting the event. This can be used, for instance, for manual PII stripping before sending.

By the time `beforeSend` is executed, all scope data has already been applied to the event. Further modification of the scope won't have any effect.


This function is called with an SDK-specific breadcrumb object before the breadcrumb is added to the scope. When nothing is returned from the function, the breadcrumb is dropped. To pass the breadcrumb through, return the first argument, which contains the breadcrumb object.
The callback typically gets a second argument (called a "hint") which contains the original object from which the breadcrumb was created to further customize what the breadcrumb should look like.


This function is called with a span object before it is sent to Sentry. You can return a modified span object, or `null`, to skip sending the span. This can be used to filter or modify spans before they are sent.

```swift
import Sentry

SentrySDK.start { options in
    options.dsn = "YOUR_DSN_HERE"
    options.beforeSendSpan = { span in
        // Filter out spans with certain operations
        if span.operation == "db.query" {
            return nil
        }
        return span
    }
}
```

```objc
@import Sentry;

[SentrySDK startWithConfigureOptions:^(SentryOptions *options) {
    options.dsn = @"YOUR_DSN_HERE";
    options.beforeSendSpan = ^SentrySpan * _Nullable(SentrySpan * _Nonnull span) {
        // Filter out spans with certain operations
        if ([span.operation isEqualToString:@"db.query"]) {
            return nil;
        }
        return span;
    };
}];
```


This function is called with a log object before it is sent to Sentry. You can return a modified log object, or `null` to skip sending the log. This can be used to filter or modify logs before they are sent.

```swift
import Sentry

SentrySDK.start { options in
    options.dsn = "YOUR_DSN_HERE"
    options.enableLogs = true
    options.beforeSendLog = { log in
        // Filter out info level logs
        if log.level == .info {
            return nil
        }
        return log
    }
}
```

```objc
@import Sentry;

[SentrySDK startWithConfigureOptions:^(SentryOptions *options) {
    options.dsn = @"YOUR_DSN_HERE";
    options.enableLogs = YES;
    options.beforeSendLog = ^SentryLog * _Nullable(SentryLog * _Nonnull log) {
        // Filter out info level logs
        if (log.level == SentryLogLevelInfo) {
            return nil;
        }
        return log;
    };
}];
```

Learn more about log filtering in the [logs documentation](/logs/).


This function is called to decide if the SDK should capture a screenshot. Return `true` to allow screenshot capture, or `false` to prevent it.

```swift
import Sentry

SentrySDK.start { options in
    options.dsn = "YOUR_DSN_HERE"
    options.attachScreenshot = true
    options.beforeCaptureScreenshot = { _ in
        // Prevent screenshots in certain views
        return !isSensitiveView()
    }
}
```

```objc
@import Sentry;

[SentrySDK startWithConfigureOptions:^(SentryOptions *options) {
    options.dsn = @"YOUR_DSN_HERE";
    options.attachScreenshot = YES;
    options.beforeCaptureScreenshot = ^BOOL(SentryEvent * _Nonnull event) {
        // Prevent screenshots in certain views
        return !isSensitiveView();
    };
}];
```


This function is called to decide if the SDK should capture a view hierarchy. Return `true` to allow view hierarchy capture, or `false` to prevent it.

```swift
import Sentry

SentrySDK.start { options in
    options.dsn = "YOUR_DSN_HERE"
    options.attachViewHierarchy = true
    options.beforeCaptureViewHierarchy = { _ in
        // Prevent view hierarchy capture in certain views
        return !isSensitiveView()
    }
}
```

```objc
@import Sentry;

[SentrySDK startWithConfigureOptions:^(SentryOptions *options) {
    options.dsn = @"YOUR_DSN_HERE";
    options.attachViewHierarchy = YES;
    options.beforeCaptureViewHierarchy = ^BOOL(SentryEvent * _Nonnull event) {
        // Prevent view hierarchy capture in certain views
        return !isSensitiveView();
    };
}];
```


**Deprecated.** Use `onLastRunStatusDetermined` instead, which is called regardless of whether the app crashed.

A block called after SDK initialization when the last execution terminated with a crash. This callback is invoked synchronously during SDK initialization, so keep any work here minimal. It is only executed once during the entire run of the program. Crash reporting is automatically disabled if a debugger is attached, and there is no guarantee this callback runs on the main thread.

```swift
import Sentry

SentrySDK.start { options in
    options.dsn = "YOUR_DSN_HERE"
    options.onCrashedLastRun = { _ in
        // Perform actions when a crash was detected on last run
        print("App crashed on last run")
    }
}
```

```objc
@import Sentry;

[SentrySDK startWithConfigureOptions:^(SentryOptions *options) {
    options.dsn = @"YOUR_DSN_HERE";
    options.onCrashedLastRun = ^(SentryEvent * _Nonnull event) {
        // Perform actions when a crash was detected on last run
        NSLog(@"App crashed on last run");
    };
}];
```


A block called shortly after SDK initialization when the crash status of the last program execution has been determined. Unlike `onCrashedLastRun`, this callback is invoked regardless of whether the app crashed:

- If the last run ended with a crash, `status` is `SentryLastRunStatus.didCrash` and `crashEvent` contains the crash event.
- If the last run did not end with a crash, `status` is `SentryLastRunStatus.didNotCrash` and `crashEvent` is `nil`.

This callback is only executed once per `SentrySDK.start(configureOptions:)` lifecycle, and it is not guaranteed to be called on the main thread. Crash reporting is automatically disabled while a debugger is attached, in which case the callback reports `didNotCrash` even if the app crashed.

```swift
import Sentry

SentrySDK.start { options in
    options.dsn = "YOUR_DSN_HERE"
    options.onLastRunStatusDetermined = { status, crashEvent in
        switch status {
        case .didCrash:
            print("App crashed on last run: \(String(describing: crashEvent))")
        case .didNotCrash:
            print("App did not crash on last run")
        @unknown default:
            break
        }
    }
}
```

```objc
@import Sentry;

[SentrySDK startWithConfigureOptions:^(SentryOptions *options) {
    options.dsn = @"YOUR_DSN_HERE";
    options.onLastRunStatusDetermined = ^(SentryLastRunStatus status, SentryEvent * _Nullable crashEvent) {
        if (status == SentryLastRunStatusDidCrash) {
            NSLog(@"App crashed on last run: %@", crashEvent);
        } else {
            NSLog(@"App did not crash on last run");
        }
    };
}];
```


## Tracing Options


A number between `0` and `1`, controlling the percentage chance a given transaction will be sent to Sentry. (`0` represents 0% while `1` represents 100%.) Applies equally to all transactions created in the app. Either this or `tracesSampler` must be defined to enable tracing.


A function responsible for determining the percentage chance a given transaction will be sent to Sentry. It will automatically be passed information about the transaction and the context in which it's being created, and must return a number between `0` (0% chance of being sent) and `1` (100% chance of being sent). Can also be used for filtering transactions, by returning 0 for those that are unwanted. Either this or `tracesSampleRate` must be defined to enable tracing.


An optional property that controls which downstream services receive tracing data, in the form of a `sentry-trace` and a `baggage` header attached to any outgoing HTTP requests.

The option may contain a list of strings or regex against which the URLs of outgoing requests are matched.
If one of the entries in the list matches the URL of an outgoing request, trace data will be attached to that request.
String entries do not have to be full matches, meaning the URL of a request is matched when it _contains_ a string provided through the option.

If `tracePropagationTargets` is not provided, trace data is attached to every outgoing request from the instrumented client.


If set to `true`, the SDK will only continue a trace if the organization ID of the incoming trace found in the `baggage` header matches the organization ID of the current Sentry client.

The client's organization ID is extracted from the DSN or can be set with the `orgId` option.

If the organization IDs do not match, the SDK will start a new trace instead of continuing the incoming one. This is useful to prevent traces of unknown third-party services from being continued in your application.


The organization ID for your Sentry project.

The SDK will try to extract the organization ID from the DSN. If it cannot be found, or if you need to override it, you can provide the ID with this option. The organization ID is used for trace propagation and features like `strictTraceContinuation`.


This option is available as of [version 9.0.0](https://github.com/getsentry/sentry-cocoa/blob/main/CHANGELOG.md#9000).

If set to `true`, the SDK adds the [W3C `traceparent` header](https://www.w3.org/TR/trace-context/) to outgoing HTTP requests.
This header is attached in addition to the `sentry-trace` and `baggage` headers.
Set this option to `true` if your backend services are instrumented with a W3C Trace Context compatible library such as OpenTelemetry and you want to continue traces from the client.

Use `tracePropagationTargets` to control which requests the `traceparent` header is attached to.


> **Note:** This feature is experimental and may have bugs. It's available from [version 8.41.0](https://github.com/getsentry/sentry-cocoa/blob/main/CHANGELOG.md#8410).

When enabled, the SDK finishes the ongoing transaction bound to the scope and links them to the crash event when your app crashes. This allows you to see the performance data leading up to a crash, helping you understand what was happening when the crash occurred.

The SDK skips adding profiles to increase the chance of keeping the transaction.

This feature requires that tracing is enabled via `tracesSampleRate` or `tracesSampler`.


## Screenshot Options

Screenshot options allow you to configure how screenshots are captured and masked when attached to error events. These options are available under `options.screenshot`.

Learn more about screenshot options in the [Screenshots documentation](/guides/ios/enriching-events/screenshots/).


When enabled, all text content in screenshots is masked. This helps ensure that no sensitive text data is exposed in screenshots sent to Sentry.


When enabled, all images in screenshots are masked. This helps ensure that no sensitive image data is exposed in screenshots sent to Sentry.


A list of view class names that should be masked in screenshots. Views matching these class names will have their content masked.


A list of view class names that should not be masked in screenshots, even if other masking options are enabled. Views matching these class names will be shown without masking.


When enabled, uses the faster view renderer V2 for capturing screenshots. This renderer reduces the performance impact of screenshot capture.

This option is enabled by default starting with SDK version 8.50.0.


When enabled, uses faster but potentially incomplete view rendering for screenshots. This can improve performance but may result in some views not being fully rendered.


## Session Replay Options

Session Replay options allow you to configure how session replays are recorded and sent to Sentry. These options are available under `options.sessionReplay`.


The sample rate for replays that begin recording immediately and last the entirety of the user's session. Specifying `0` means no sessions are recorded, `1.0` means all sessions are recorded.

Learn more in the [Session Replay documentation](/session-replay/).


The sample rate for replays that are recorded when an error occurs. A 30-second replay buffer prior to the error is included. Specifying `0` means no error replays are recorded, `1.0` means all error replays are recorded.

Learn more in the [Session Replay documentation](/session-replay/).


When enabled, all text in the app is masked during session replay by drawing a black rectangle over it.

Learn more in the [Using Custom Masking for Session Replay](/session-replay/customredact/) documentation.


When enabled, all non-bundled images in the app are masked during session replay by drawing a black rectangle over them.

Learn more in the [Using Custom Masking for Session Replay](/session-replay/customredact/) documentation.


The quality of the session replay video. Higher quality increases CPU and bandwidth usage. Available values: `low` (80% scale, 20k bitrate), `medium` (100% scale, 40k bitrate), `high` (100% scale, 60k bitrate).


A list of custom `UIView` subclasses that should be masked during session replay. Every child of a masked view is also masked.

Learn more in the [Using Custom Masking for Session Replay](/session-replay/customredact/) documentation.


A list of custom `UIView` subclasses to be ignored during the masking step of session replay. Views of these classes are not masked, but their children may be. This property takes precedence over `maskedViewClasses`.

Learn more in the [Using Custom Masking for Session Replay](/session-replay/customredact/) documentation.


Adds a view type pattern to the set of excluded view types, preventing the SDK from traversing their subtrees during redaction. Matching uses partial string containment against `type(of: view).description()`. Use this to prevent crashes caused by traversing problematic view hierarchies.

```swift
options.sessionReplay.excludeViewTypeFromSubtreeTraversal("MyProblematicView")
```


Removes a view type from the excluded set, allowing its subtree to be traversed again. Matching uses exact string matching. Use this to re-enable traversal for a view type that was excluded by default.

```swift
options.sessionReplay.includeViewTypeInSubtreeTraversal("CameraUI.ChromeSwiftUIView")
```


When enabled, uses a faster view renderer for session replays that can be up to 4-5x faster than the default renderer. This reduces main thread interruptions and visual lag.


When enabled, uses faster but potentially incomplete view rendering for session replays. This can improve performance but may result in some views not being fully rendered in the replay. Requires `enableViewRendererV2` to be enabled.

> **Warning:** We discourage using this option as it can result in incomplete or missing views in session replays, which may make debugging more difficult. Only enable this option if you understand the trade-offs and have thoroughly tested your application.

Learn more about session replay performance in the [Performance Overhead](/session-replay/performance-overhead/) documentation.


## Profiling Options

Profiling options allow you to configure how profiling data is collected. Set these via the `options.configureProfiling` closure, which receives a `SentryProfileOptions` object.

```swift
options.configureProfiling = { profiling in
    profiling.lifecycle = .trace
    profiling.sessionSampleRate = 1.0
    profiling.profileAppStarts = true
}
```

```objc
options.configureProfiling = ^(SentryProfileOptions *profiling) {
    profiling.lifecycle = SentryProfileLifecycleTrace;
    profiling.sessionSampleRate = 1.0;
    profiling.profileAppStarts = YES;
};
```


The mode for starting and stopping the profiler:

- `manual` — Profiling is controlled manually via `SentrySDK.startProfiler()` and `SentrySDK.stopProfiler()`. Profiling is independent of transactions and spans.
- `trace` — Profiling starts automatically when there is at least one active root span, and stops when there are no root spans. This mode requires tracing to be enabled.


The percentage of profile sessions to sample. Specifying `0` means no profiles are collected, `1.0` means all sessions are profiled.

The sample decision is evaluated when the SDK starts and on each subsequent foreground event. Backgrounding and foregrounding the app starts a new profile session.


When enabled, the profiler starts as early as possible during the app lifecycle, allowing you to profile app startup performance. The `sessionSampleRate` is evaluated on the previous launch and only takes effect when app start profiling activates on the next launch.

If `lifecycle` is `manual`, profiling starts automatically on startup but you must call `SentrySDK.stopProfiler()` when your app startup is complete. If `lifecycle` is `trace`, profiling starts automatically on startup and stops when the root span associated with app startup ends.

Learn more about profiling in the [Profiling documentation](/profiling/).


## Network & Performance Options


A read-only property that indicates whether tracing is enabled. This property is `true` when either `tracesSampleRate` or `tracesSampler` is configured.


When enabled, the SDK tracks performance for UIViewController subclasses and HTTP requests automatically. It also measures the app start and slow and frozen frames.

Performance Monitoring must be enabled for this flag to take effect. Learn more about [Performance Monitoring](/tracing/).


When enabled, the SDK creates transactions for UI events like button clicks, switch toggles, and other UI elements that use UIControl `sendAction:to:forEvent:`.

This feature is unavailable for SwiftUI. Learn more in the [User Interaction Tracing](/tracing/instrumentation/automatic-instrumentation/#user-interaction-tracing) documentation.


Report pre-warmed app starts by dropping the first app start spans if pre-warming paused during these steps. This approach will shorten the app start duration, but it represents the duration a user has to wait after clicking the app icon until the app is responsive.

This option is enabled by default starting with SDK version 9.0.0. Learn more in the [Prewarmed App Start Tracing](/tracing/instrumentation/automatic-instrumentation/#prewarmed-app-start-tracing) documentation.


When enabled, the SDK tracks performance for HTTP requests if auto performance tracking and `enableSwizzling` are enabled.

Learn more in the [Network Tracking](/tracing/instrumentation/automatic-instrumentation/#network-tracking) documentation.


When enabled, the SDK tracks performance for file I/O reads and writes with NSData if auto performance tracking and `enableSwizzling` are enabled.

Learn more in the [File I/O Tracing](/tracing/instrumentation/automatic-instrumentation/#file-io-tracing) documentation.


When enabled, the SDK tracks the performance of Core Data operations. It requires enabling performance monitoring.

Learn more in the [Core Data Tracing](/tracing/instrumentation/automatic-instrumentation/#core-data-tracing) documentation.


When enabled, every UIViewController tracing transaction will wait for a call to `SentrySDK.reportFullyDisplayed()`. Use this in conjunction with `enableUIViewControllerTracing`. If `SentrySDK.reportFullyDisplayed()` is not called, the transaction will finish automatically after 30 seconds and the `Time to full display` span will be finished with a `DeadlineExceeded` status.

Learn more in the [Time to Full Display](/tracing/instrumentation/automatic-instrumentation/#time-to-full-display) documentation.


Set as the delegate on the URLSession used for network tasks. This allows you to customize the URLSession behavior while still allowing Sentry to track network requests.


Use a custom URLSession with your configuration for sending requests to Sentry. This allows you to use your own URLSession configuration, for example, to configure proxy settings or custom SSL certificates.


## Swizzling Options


Whether the SDK should use swizzling or not. When turned off, the following features are disabled: breadcrumbs for touch events and navigation with UIViewControllers, automatic instrumentation for UIViewControllers, automatic instrumentation for HTTP requests, automatic instrumentation for file I/O with NSData, and automatically added sentry-trace header to HTTP requests for distributed tracing.

Learn more in the [Swizzling](/configuration/swizzling/) documentation.


A set of class names to exclude from swizzling. The SDK checks whether the class’s name contains any value in this list. If it does, the class is skipped. For example, if you add `MyUIViewController` to this list, the SDK excludes the following classes from swizzling: `YourApp.MyUIViewController`, `YourApp.MyUIViewControllerA`, `MyApp.MyUIViewController`.

This option is available with SDK version 8.23.0 and above. Learn more in the [Swizzling](/configuration/swizzling/) documentation.


When enabled, the SDK tracks performance for file I/O reads and writes with NSData if auto performance tracking and `enableSwizzling` are enabled.

Learn more in the [File I/O Tracing](/tracing/instrumentation/automatic-instrumentation/#file-io-tracing) documentation.


When enabled, the SDK tracks performance for file I/O operations with NSFileManager if auto performance tracking and `enableSwizzling` are enabled.

This feature is currently experimental and disabled by default. Learn more in the [File I/O Tracing](/tracing/instrumentation/automatic-instrumentation/#file-io-tracing) documentation.


## App Hang Options


When enabled, the SDK tracks when the application stops responding for a specific amount of time defined by the `appHangTimeoutInterval` option.

On iOS, tvOS and visionOS, the SDK can differentiate between fully-blocking and non-fully-blocking app hangs. A fully-blocking app hang is when the main thread is stuck completely, and the app can't render a single frame. A non-fully-blocking app hang is when the app appears stuck to the user but can still render a few frames.

App Hang tracking is automatically disabled if a debugger is attached. Learn more in the [App Hangs](/configuration/app-hangs/) documentation.


The minimum amount of time an app should be unresponsive to be classified as an App Hang. The actual amount may be a little longer.

Avoid using values below 100 ms, as this can result in a high volume of app hang events being sent.

Learn more in the [App Hangs](/configuration/app-hangs/) documentation.


## MetricKit Options


When enabled, the SDK subscribes to MetricKit diagnostic reports and sends MXHangDiagnostic, MXDiskWriteExceptionDiagnostic, and MXCPUExceptionDiagnostic to Sentry.

This feature is available on SDK version 8.14.0 and up. The SDK supports this feature from iOS 15 and up and macOS 12 and up because in these versions, MetricKit delivers diagnostic reports immediately, which allows the Sentry SDK to apply current data from the scope.

Learn more in the [MetricKit](/configuration/metric-kit/) documentation.


When enabled, the SDK adds the raw MXDiagnosticPayloads as an attachment to the converted SentryEvent. You need to enable `enableMetricKit` for this flag to work.

This feature is available on SDK version 8.29.0 and up.

Learn more in the [MetricKit](/configuration/metric-kit/) documentation.


## Other Options


When enabled, the SDK adds breadcrumbs for various system events.


The maximum size for each attachment in bytes.

Please also check the maximum attachment size of relay to make sure your attachments don't get discarded there.


If enabled, the view hierarchy attachment will contain view `accessibilityIdentifier`. Set it to `false` if your project uses `accessibilityIdentifier` for PII.


This feature is only available from Xcode 13 and from macOS 12.0, iOS 15.0, tvOS 15.0, watchOS 8.0.

This is an experimental feature and may still have bugs. When enabled, the SDK stitches the call to Swift Async functions in one consecutive stack trace.

Learn more in the [Experimental Features](/features/experimental-features/) documentation.


The path where the SDK stores data before sending it to Sentry. By default, the SDK uses `NSSearchPathForDirectoriesInDomains(NSCachesDirectory, NSUserDomainMask, true)`, which resolves to:
- `~/Library/Caches/` for non-sandboxed macOS apps
- `~/Library/Containers/{BundleID}/Data/Library/Caches/` for sandboxed macOS apps
- `~/Library/Caches/` (within the app's sandbox) for iOS apps

The data is persisted locally and sent to Sentry when network connectivity is available.

We recommend only changing this when the default can't be accessed, such as in security environments or when you need to use a different storage location.


## Spotlight


Whether to enable Spotlight for local development. Spotlight is a local development tool that allows you to inspect Sentry events locally.

This option is primarily useful for local development and debugging.


The Spotlight URL for local development.

This option is only used when `enableSpotlight` is set to `true`.


## Metrics Options


When enabled, the SDK can send metrics to Sentry. Note that metrics are not collected automatically — you must manually call the `SentrySDK.metrics` API to record counters, gauges, and distributions.

Learn more in the [Metrics documentation](/metrics/).


Use this callback to filter or modify metrics before they're sent to Sentry. Return `nil` to drop the metric.

The callback receives a `SentryMetric` struct and must return either a modified metric or `nil` to drop it. Attributes use the `SentryAttributeValue` protocol, so you can assign valid types directly (`String`, `Bool`, `Int`, `Double`, `Float`, or arrays of these types).

```swift
import Sentry

SentrySDK.start { options in
    options.dsn = "YOUR_DSN_HERE"
    // Metrics are enabled by default, no need to set enableMetrics = true
    options.beforeSendMetric = { metric in
        // Create a mutable copy (SentryMetric is a struct)
        var metric = metric

        // Drop metrics with specific attributes
        if case .boolean(let dropMe) = metric.attributes["dropMe"], dropMe {
            return nil
        }

        // Modify metric attributes using literals
        metric.attributes["processed"] = true
        metric.attributes["processed_at"] = "2024-01-01"

        return metric
    }
}
```


**Removed in version 9.12.0** — Metrics has graduated to GA. Use the top-level `enableMetrics` option instead. See [sentry-cocoa#7842](https://github.com/getsentry/sentry-cocoa/pull/7842).


**Removed in version 9.12.0** — Metrics has graduated to GA. Use the top-level `beforeSendMetric` option instead. See [sentry-cocoa#7842](https://github.com/getsentry/sentry-cocoa/pull/7842).
