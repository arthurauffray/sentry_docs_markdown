# Set Up Android Profiling


Learn how to enable profiling in your app if it is not already set up.


<!-- Platform-specific content: profiling/index/preface -->

<!-- Platform-specific content: profiling/index/why-profiling -->


> **Important:** Profiling uses the Android runtime's `tracer` under the hood to sample threads. There are known issues that this `tracer` can cause crashes in certain circumstances. See this [troubleshooting](/profiling/troubleshooting#i-see-elevated-number-of-crashes-in-the-android-runtime-when-profiling-is-activated) entry for more information.

## Installation

Android UI Profiling is available starting in SDK version `8.7.0`.
The transaction-based profiler is available on SDK versions `6.16.0` and higher through [its options](/configuration/options/#transaction-based-profiling-options).

## Enabling UI Profiling

UI Profiling supports two modes: `manual` and `trace`. These modes are mutually exclusive and cannot be used at the same time.

In `manual` mode, the profiling data collection can be managed via calls to `Sentry.profiler.startProfiler` and `Sentry.profiler.stopProfiler`. You are entirely in the in control of when the profiler runs.

In `trace` mode, the profiler manages its own start and stop calls, which are based on spans: the profiler continues to run while there is at least one active sampled span, and stops when there are no active sampled spans.

Sentry SDK supports an additional `profileSessionSampleRate` that will enable or disable profiling for the entire [session](/configuration/releases/#sessions). This sampling decision is evaluated only once per session.

### Enabling Trace Lifecycle UI Profiling

To enable trace profiling, set the lifecycle to `trace`. Trace profiling requires tracing to be enabled.

Check out the [tracing setup documentation](/tracing/) for more detailed information on how to configure sampling. Setting the sample rate to 1.0 means all transactions will be captured.

By default, some transactions will be created automatically for common operations like loading a view controller/activity and app startup.

```xml
<application>

  <!-- Enable tracing, needed for profiling `trace` mode, adjust in production env -->

  <!-- Enable UI profiling, adjust in production env. This is evaluated only once per session -->


  <!-- Enable profiling on app start. The app start profile will be stopped automatically when the app start root span finishes -->

</application>
```

```java


// App main Application class
public class MyApplication extends Application {

  @Override
  public void onCreate() {
    super.onCreate();
     SentryAndroid.init(
        this,
        options -> {
          options.setDsn("YOUR_DSN_HERE");
          // Enable tracing, needed for profiling `trace` mode, adjust in production env
          options.setTracesSampleRate(1.0);
          // Enable UI profiling, adjust in production env. This is evaluated only once per session
          options.setProfileSessionSampleRate(1.0);
          options.setProfileLifecycle(ProfileLifecycle.TRACE);
          // Enable profiling on app start. The app start profile will be stopped automatically when the app start root span finishes
          options.setStartProfilerOnAppStart(true);
        });
  }
}
```

```kotlin
import io.sentry.ProfileLifecycle
import io.sentry.android.core.SentryAndroid

// App main Application class
class MyApplication : Application() {

  override fun onCreate() {
     super.onCreate()
     SentryAndroid.init(
        this,
        { options ->
          options.dsn = "YOUR_DSN_HERE"
          // Enable tracing, needed for profiling `trace` mode, adjust in production env
          options.tracesSampleRate = 1.0
          // Enable UI profiling, adjust in production env. This is evaluated only once per session
          options.profileSessionSampleRate = 1.0
          options.profileLifecycle = ProfileLifecycle.TRACE
          // Enable profiling on app start. The app start profile will be stopped automatically when the app start root span finishes
          options.isStartProfilerOnAppStart = true
         })
  }
}
```

### Enabling Manual Lifecycle UI Profiling

To enable manual profiling, set the lifecycle to `manual`. Manual profiling does not require tracing to be enabled.

```xml
<application>

  <!-- Enable UI profiling, adjust in production env. This is evaluated only once per session -->


  <!-- Enable profiling on app start. The app start profile has to be stopped through Sentry.stopProfiler() -->

</application>
```

```java


// App main Application class
public class MyApplication extends Application {

  @Override
  public void onCreate() {
    super.onCreate();
     SentryAndroid.init(
        this,
        options -> {
          options.setDsn("YOUR_DSN_HERE");
          // Enable UI profiling, adjust in production env. This is evaluated only once per session
          options.setProfileSessionSampleRate(1.0);
          options.setProfileLifecycle(ProfileLifecycle.MANUAL);
          // Enable profiling on app start. The app start profile has to be stopped through Sentry.stopProfiler()
          options.setStartProfilerOnAppStart(true);
        });
    // Start profiling, if lifecycle is set to `manual` and startProfilerOnAppStart is set to `true`
    Sentry.startProfiler();
    // Stop profiling, if lifecycle is set to `manual` and startProfilerOnAppStart is set to `true`.
    // This call is optional. If you don't stop the profiler, it will keep profiling your application until the process exits.
    Sentry.stopProfiler();
  }
}
```

```kotlin
import io.sentry.ProfileLifecycle
import io.sentry.Sentry
import io.sentry.android.core.SentryAndroid

// App main Application class
class MyApplication : Application() {

  override fun onCreate() {
     super.onCreate()
     SentryAndroid.init(
        this,
        { options ->
          options.dsn = "YOUR_DSN_HERE"
          // Enable UI profiling, adjust in production env. This is evaluated only once per session
          options.profileSessionSampleRate = 1.0
          options.profileLifecycle = ProfileLifecycle.MANUAL
          // Enable profiling on app start. The app start profile has to be stopped through Sentry.stopProfiler()
          options.isStartProfilerOnAppStart = true
         })
    // Start profiling, if lifecycle is set to `manual` and startProfilerOnAppStart is set to `true`
    Sentry.startProfiler()
    // Stop profiling, if lifecycle is set to `manual` and startProfilerOnAppStart is set to `true`.
    // This call is optional. If you don't stop the profiler, it will keep profiling your application until the process exits.
    Sentry.stopProfiler()
  }
}
```

### Enabling Transaction-Based Profiling

> **Note:** This mode will eventually be deprecated, and it's recommended to upgrade to UI Profiling. The same behaviour, without the 30 seconds limitation, can be achieved with the [Trace Lifecycle UI Profiling](/profiling/#enabling-trace-lifecycle-ui-profiling). In order to upgrade to UI Profiling, you also need to remove the [transaction-based profiling options](/configuration/options/#transaction-based-profiling-options) from your configuration.
> Android transaction-based profiling is available starting in SDK version `6.16.0` and is supported on API level 22 and up.
> App start profiling is available starting in SDK version `7.3.0`.

The transaction-based profiling only runs in tandem with performance transactions that were started either automatically or manually with `Sentry.startTransaction`, and stops automatically after 30 seconds (unless you manually stop it earlier). Naturally, this limitation makes it difficult to get full coverage of your app's execution.

```xml
<application>

  <!-- Enable tracing, needed for legacy profiling, adjust in production env -->

  <!-- Enable transaction-based profiling, adjust in production env. This is relative to traces sample rate -->

  <!-- Enable profiling on app start -->

</application>
```

```java


// App main Application class
public class MyApplication extends Application {

  @Override
  public void onCreate() {
    super.onCreate();
     SentryAndroid.init(
        this,
        options -> {
          options.setDsn("YOUR_DSN_HERE");
          // Enable tracing, needed for legacy profiling, adjust in production env
          options.setTracesSampleRate(1.0);
          // Enable transaction-based profiling, adjust in production env. This is relative to traces sample rate
          options.setProfilesSampleRate(1.0);
          // Enable profiling on app start
          options.setEnableAppStartProfiling(true);
        });
  }
}
```

```kotlin
import io.sentry.ProfileLifecycle
import io.sentry.Sentry
import io.sentry.android.core.SentryAndroid

// App main Application class
class MyApplication : Application() {
  override fun onCreate() {
     super.onCreate()
     SentryAndroid.init(
        this,
        { options ->
          options.dsn = "YOUR_DSN_HERE"
          // Enable tracing, needed for profiling `trace` mode, adjust in production env
          options.tracesSampleRate = 1.0
          // Enable transaction-based profiling, adjust in production env. This is relative to traces sample rate
          options.profilesSampleRate = 1.0
          // Enable profiling on app start
          options.isEnableAppStartProfiling = true
         })
  }
}
```

> **Note:** The SDK won't run app start profiling the very first time the app runs, as the SDK won't have read the options by the time the profile should run.
> The SDK will set the `isForNextAppStart` flag in `TransactionContext` if app start profiling is enabled.
