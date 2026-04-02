# Features


Learn about the features of Sentry's Flutter SDK.


Sentry's Flutter SDK enables automatic reporting of errors and exceptions, and identifies performance issues in your application. The below, is a list of features that are available as part of this SDK.

**Features:**

- Under the hood the SDK relies on [Sentry's Dart SDK](/platforms/dart):
  - You need at least Dart `3.5.0` and Flutter `3.24.0`.
  - This SDK includes all the [Features of Sentry's Dart SDK](/platforms/dart/features).
- Automatic native crash error tracking (using both [Android](/platforms/android) and [iOS](/platforms/apple/guides/ios)), including:
  - Java, Kotlin, C, and C++ code for Android.
  - ObjC, Swift, and C for iOS.
- Automatic detection of [Application Not Responding (ANR)](/platforms/android/configuration/app-not-respond) on Android and [App Hangs](/platforms/apple/guides/ios/configuration/app-hangs/) on iOS.
- Offline storage of events.
- Events [enriched](/enriching-events/context) with device data.
- Breadcrumbs automatically captured:
  - by the [Flutter SDK](/enriching-events/breadcrumbs/#automatic-breadcrumbs).
  - via the Native SDKs [Automatic Breadcrumbs for Android](/platforms/android/enriching-events/breadcrumbs/#automatic-breadcrumbs) and [Automatic Breadcrumbs for iOS](/platforms/apple/enriching-events/breadcrumbs/#automatic-breadcrumbs).
  - as well as `http` with the [Dart SDK](/platforms/dart/enriching-events/breadcrumbs/#automatic-breadcrumbs).
- Integrations for sqflite, routing and more. For a complete list, see [integrations](/integrations).
- [Release Health](/product/releases/health) tracks crash free
  users and sessions.
- [Attachments](/enriching-events/attachments) that
  can enrich your event by storing additional files, such as config or log
  files.
- [Tracing](/tracing) that can track:
    - [App start time](/integrations/app-start-instrumentation)
    - [Time to Initial Display and Time to Full Display](/integrations/routing-instrumentation/#time-to-initial-display)
    - [Slow and Frozen Frames](/integrations/slow-and-frozen-frames-instrumentation)
    - [User Interaction](/integrations/user-interaction-instrumentation) which include clicks, long clicks, taps and so on.
    - For a complete list see [automatic instrumentations](/tracing/instrumentation/automatic-instrumentation).
- [User Feedback](/user-feedback), providing the
  ability to collect user feedback when an unexpected event occurs.
- [Screenshot](/enriching-events/screenshots) and [View Hierarchy](/enriching-events/viewhierarchy) attachments for errors.
- [Profiling](/profiling) collects detailed
  information about your code at the function level.
    - Profiling is currently supported on **iOS** and **macOS**.
    - It captures profiles across multiple language layers, including native languages (such as Swift and Objective-C) as well as Dart.
- [Source Context](/data-management/debug-files/source-context) shows snippets of code around the location of stack frames.
- [Sentry Dart Plugin](/upload-debug) makes
  uploading debug symbols easy and automatic.
- [Metrics](/metrics) allow you to send counters,
  gauges, and distributions to track application health alongside errors and
  traces.

**Web Limitations:**

Sentry supports Flutter Web as well, with the following limitations:

- Issue titles are not human-readable, as they show the minified name.
- Stack traces aren't symbolicated when compiled using WebAssembly (WASM).
- Stack traces are not symbolicated when loaded as a browser extension.
- Offline caching isn't supported for exceptions.

**Desktop Limitations:**

Sentry supports Flutter on Linux and Windows as well, with the following limitations:

- Native crashes are not supported on Windows.
- [Release Health](/product/releases/health/) isn't supported.

When running on macOS, you can expect the same feature set as on iOS.
