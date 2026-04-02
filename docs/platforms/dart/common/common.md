# Dart


On this page, we get you up and running with Sentry's Dart SDK.

> **Note:** If you don't already have an account and Sentry project established, head over to [sentry.io](https://sentry.io/signup/), then return to this page.

## Features

In addition to capturing errors, you can monitor interactions between multiple services or applications by [enabling tracing](/concepts/key-terms/tracing/).

Select which Sentry features you'd like to install in addition to Error Monitoring to get the corresponding installation and configuration instructions below.

> **Note:** Sentry provides a dedicated [Flutter SDK](/platforms/dart/guides/flutter) as well.


## Install


Sentry captures data by using an SDK within your application's runtime.

```yml
dependencies:
  sentry: ^{{@inject packages.version('sentry.dart') }}
```

## Configure

To capture all errors, initialize the Sentry Dart SDK as soon as possible.


```dart

Future<void> main() async {
  await Sentry.init((options) {
    options.dsn = 'YOUR_DSN_HERE';
    // Adds request headers and IP for users, for more info visit:
    // https://docs.sentry.io/platforms/dart/data-management/data-collected/
    options.sendDefaultPii = true;
    // 
    // Set tracesSampleRate to 1.0 to capture 100% of transactions for tracing.
    // We recommend adjusting this value in production.
    options.tracesSampleRate = 1.0;
    // 
  });

  // you can also configure SENTRY_DSN, SENTRY_RELEASE, SENTRY_DIST, and
  // SENTRY_ENVIRONMENT via Dart environment variable (--dart-define)
}
```

## Verify

Verify that your app is sending events to Sentry by adding the following snippet, which includes an intentional error. You should see the error reported in Sentry within a few minutes.

```dart

try {
  throw StateError('Sentry Test Error');
} catch (exception, stackTrace) {
  await Sentry.captureException(
    exception,
    stackTrace: stackTrace,
  );
}
```

## Next Steps

- Explore [practical guides](/guides/) on what to monitor, log, track, and investigate after setup
- [Learn about the features of Sentry's Dart SDK](/features)
- [Add performance instrumentation to your app](/tracing/instrumentation)
