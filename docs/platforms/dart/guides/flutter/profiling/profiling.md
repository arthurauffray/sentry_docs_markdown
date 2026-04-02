# Set Up Profiling


Learn how to enable profiling in your app if it is not already set up.


<!-- Platform-specific content: profiling/index/preface -->

<!-- Platform-specific content: profiling/index/why-profiling -->


The profiling feature captures profiles across multiple language layers, including native languages (such as Swift and Objective-C) as well as Dart.

> **Note:** Flutter Profiling is currently in Alpha and available only for **iOS** and **macOS**, requiring SDK version 7.12.0 or later.

## Enable Tracing

Profiling depends on Sentry’s Tracing product being enabled beforehand. To enable tracing in the SDK:


```dart
SentryFlutter.init(
  (options) => {
    options.dsn = 'YOUR_DSN_HERE';
+   // We recommend adjusting this value in production:
+   options.tracesSampleRate = 1.0;
  },
  appRunner: () => runApp(MyApp()),
);
```

Check out the [tracing setup documentation](/tracing/) for more detailed information on how to configure sampling. Setting the sample rate to 1.0 means all transactions will be captured.

## Enable Profiling

To enable profiling, set the `profilesSampleRate`:


```dart
SentryFlutter.init(
  (options) => {
    options.dsn = 'YOUR_DSN_HERE';
    // We recommend adjusting this value in production:
    options.tracesSampleRate = 1.0;
+   // The sampling rate for profiling is relative to tracesSampleRate
+   // Setting to 1.0 will profile 100% of sampled transactions:
+   options.profilesSampleRate = 1.0;
  },
  appRunner: () => runApp(MyApp()),
);
```
