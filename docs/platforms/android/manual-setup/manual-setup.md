# Manual Setup


Learn how to set up the SDK manually.


If you can't (or prefer not to) run the [automatic setup](/platforms/android/#install), you can follow the instructions below to configure your application manually.

## Installation

The easiest way to get started is to install the Sentry Android Gradle plugin to your app module's `build.gradle` file.

```groovy
plugins {
  id "com.android.application"
  id "io.sentry.android.gradle" version "{{@inject packages.version('sentry.java.android.gradle-plugin', '3.0.0') }}"
}
```

```kotlin
plugins {
  id("com.android.application")
  id("io.sentry.android.gradle") version "{{@inject packages.version('sentry.java.android.gradle-plugin', '3.0.0') }}"
}
```

Version `{{@inject packages.version('sentry.java.android.gradle-plugin', '3.0.0') }}` of the plugin will automatically add the Sentry Android SDK (version `{{@inject packages.version('sentry.java.android', '4.2.0') }}`) to your app.

### Manual Installation

If you don't want the Sentry Gradle plugin to install the Sentry SDK automatically, you can define the dependency directly in the `build.gradle` file of your app module.

```groovy
dependencies {
    implementation 'io.sentry:sentry-android:{{@inject packages.version('sentry.java.android', '4.2.0') }}'
}
```

```kotlin
dependencies {
    implementation("io.sentry:sentry-android:{{@inject packages.version('sentry.java.android', '4.2.0') }}")
}
```

> **Note:** If you're using multiple Sentry dependencies, you can add a [bill of materials](/platforms/android/configuration/bill-of-materials) to avoid specifying the version of each dependency.

## Configuration via AndroidManifest.xml

Configuration is done via the application `AndroidManifest.xml`. Here's an example config which should get you started:


```xml
<application>
  <!-- Required: set your sentry.io project identifier (DSN) -->

  <!-- Add data like request headers, user ip address and device name, see https://docs.sentry.io/platforms/android/data-management/data-collected/ for more info -->

  <!-- enable automatic traces for user interactions (clicks, swipes, scrolls) -->

  <!-- enable screenshot for crashes -->

  <!-- enable view hierarchy for crashes -->

  <!-- enable the performance API by setting a sample-rate, adjust in production env -->

  <!-- Enable UI profiling, adjust in production env. This is evaluated only once per session -->

  <!-- Set profiling mode. For more info see https://docs.sentry.io/platforms/android/profiling/#enabling-ui-profiling -->

  <!-- Enable profiling on app start. The app start profile will be stopped automatically when the app start root span finishes -->

  <!-- record session replays for 100% of errors and 10% of sessions -->


  <!-- If your application has strict PII requirements we recommend using the Canvas screenshot strategy. 
  See the Android Session Replay documentation for details: https://docs.sentry.io/platforms/android/session-replay/#screenshot-strategy -->
  <!-- <meta-data android:name="io.sentry.session-replay.screenshot-strategy" android:value="canvas" /> -->

  <!-- enable logs to be sent to Sentry. Use Sentry.logger() to capture logs or check the available integrations that capture logs automatically: https://docs.sentry.io/platforms/android/logs/#integrations -->

  <!-- enable tombstone support for richer Native crashes context. See more at https://docs.sentry.io/platforms/android/configuration/tombstones/ -->

</application>
```

Under the hood, Sentry uses a `ContentProvider` to initialize the SDK based on the values provided above. This way, the SDK can capture important crashes and metrics right from the app start.

## Configuration via SentryOptions

Initialize the SDK manually when you need to provide additional configuration to the SDK that cannot be specified in the manifest.

To initialize the SDK manually, disable the auto-initialization. You can do so by adding the following line to your manifest:

```xml
<application>

</application>
```

Or, to completely remove the merging of the `ContentProvider`:

```xml
<application>

</application>
```

The next step is to initialize the SDK directly in your code.

The SDK can catch errors and crashes only after you've initialized it. For that reason, we recommend calling `SentryAndroid.init` in your Application class as soon as the application is created. If you don't already have a custom Application class, [check out the official docs on how to create one](https://developer.android.com/reference/android/app/Application).

Configuration options will be loaded from the manifest so that you don't need to have the static properties in your code. In the `init` method, you can provide a callback that will modify the configuration and also register new options.

```kotlin


import io.sentry.SentryOptions

class MyApplication : Application() {
  override fun onCreate() {
    super.onCreate()

    SentryAndroid.init(this) { options ->
      // Required: set your sentry.io project identifier (DSN)
      options.dsn = "YOUR_DSN_HERE"
      // Add data like request headers, user ip address and device name, see https://docs.sentry.io/platforms/android/data-management/data-collected/ for more info
      options.isSendDefaultPii = true
      // enable automatic traces for user interactions (clicks, swipes, scrolls)
      options.isEnableUserInteractionTracing = true
      // enable screenshot for crashes
      options.isAttachScreenshot = true
      // enable view hierarchy for crashes
      options.isAttachViewHierarchy = true
      // enable the performance API by setting a sample-rate, adjust in production env
      options.tracesSampleRate = 1.0
      // enable UI profiling, adjust in production env. This is evaluated only once per session
      options.profileSessionSampleRate = 1.0
      // set profiling mode. For more info see https://docs.sentry.io/platforms/android/profiling/#enabling-ui-profiling
      options.profileLifecycle = ProfileLifecycle.TRACE
      // enable profiling on app start. The app start profile will be stopped automatically when the app start root span finishes
      options.isStartProfilerOnAppStart = true
      // record session replays for 100% of errors and 10% of sessions
      options.sessionReplay.sessionSampleRate = 0.1
      options.sessionReplay.onErrorSampleRate = 1.0

      // If your application has strict PII requirements we recommend using the Canvas screenshot strategy.
      // See the Android Session Replay documentation for details: https://docs.sentry.io/platforms/android/session-replay/#screenshot-strategy
      // options.sessionReplay.screenshotStrategy = ScreenshotStrategyType.CANVAS

      // enable logs to be sent to Sentry. Use Sentry.logger() to capture logs or check the available integrations that capture logs automatically: https://docs.sentry.io/platforms/android/logs/#integrations
      options.logs.isEnabled = true;

      // enable tombstone support for richer Native crashes context. See more at https://docs.sentry.io/platforms/android/configuration/tombstones/
      options.isTombstoneEnabled = true;

      // Add a callback that will be used before the event is sent to Sentry.
      // With this callback, you can modify the event or, when returning null, also discard the event.
      options.beforeSend =
        SentryOptions.BeforeSendCallback { event, hint ->
          if (SentryLevel.DEBUG == event.level) {
            null
          } else {
            event
          }
        }
    }
  }
}
```

```java


public class MyApplication extends Application {
  public void onCreate() {
    super.onCreate();

    SentryAndroid.init(this, options -> {
      // Required: set your sentry.io project identifier (DSN)
      options.setDsn("YOUR_DSN_HERE");
      // Add data like request headers, user ip address and device name, see https://docs.sentry.io/platforms/android/data-management/data-collected/ for more info
      options.setSendDefaultPii(true);
      // enable automatic traces for user interactions (clicks, swipes, scrolls)
      options.setEnableUserInteractionTracing(true);
      // enable screenshot for crashes
      options.setAttachScreenshot(true);
      // enable view hierarchy for crashes
      options.setAttachViewHierarchy(true);
      // enable the performance API by setting a sample-rate, adjust in production env
      options.setTracesSampleRate(1.0);
      // enable UI profiling, adjust in production env. This is evaluated only once per session
      options.setProfileSessionSampleRate(1.0);
      // set profiling mode. For more info see https://docs.sentry.io/platforms/android/profiling/#enabling-ui-profiling
      options.setProfileLifecycle(ProfileLifecycle.TRACE);
      // enable profiling on app start. The app start profile will be stopped automatically when the app start root span finishes
      options.setStartProfilerOnAppStart(true);
      // record session replays for 100% of errors and 10% of sessions
      options.getSessionReplay().setSessionSampleRate(0.1);
      options.getSessionReplay().setOnErrorSampleRate(1.0);

      // If your application has strict PII requirements we recommend using the Canvas screenshot strategy.
      // See the Android Session Replay documentation for details: https://docs.sentry.io/platforms/android/session-replay/#screenshot-strategy
      // options.getSessionReplay().setScreenshotStrategy(ScreenshotStrategyType.CANVAS);

      // enable logs to be sent to Sentry. Use Sentry.logger() to capture logs or check the available integrations that capture logs automatically: https://docs.sentry.io/platforms/android/logs/#integrations
      options.getLogs().setEnabled(true);

      // enable tombstone support for richer Native crashes context. See more at https://docs.sentry.io/platforms/android/configuration/tombstones/
      options.setTombstoneEnabled(true);

      // Add a callback that will be used before the event is sent to Sentry.
      // With this callback, you can modify the event or, when returning null, also discard the event.
      options.setBeforeSend((event, hint) -> {
        if (SentryLevel.DEBUG.equals(event.getLevel())) {
          return null;
        } else {
          return event;
        }
      });
    });
  }
}
```

Additional options can be found [on our dedicated options page](/configuration/options/).
