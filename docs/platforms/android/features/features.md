# Features


Learn about the features of Sentry's Android SDK.


Sentry's Android SDK enables automatic reporting of errors and exceptions, and identifies performance issues in your application. The below, is a list of features that are available as part of this SDK.

**Already using Sentry for Android? Here are some recent highlights**

We released [Performance-V2](/tracing/instrumentation/perf-v2/),
a set of experimental features to give you more details about app start performance and frame delay on a span level.

We released [Source Context](/enhance-errors/source-context), which shows snippets of code around the location of stack frames.

Let us know if you have feedback by filing a [GitHub issue](https://github.com/getsentry/sentry-java/issues/new?assignees=&labels=Platform%3A+Android%2CType%3A+Bug&template=bug_report_android.yml).


- Native Development Kit (NDK), the set of tools that allows you to use C and C++ with Android.
- Events [enriched with device data](/enriching-events/context).
- Offline caching. (If a device is offline, we'll send a report once the application has been restarted.)
- [Automatic breadcrumbs](/enriching-events/breadcrumbs/#automatic-breadcrumbs) for:
  - Android activity lifecycle events.
  - Application lifecycle events.
  - System events such as: low battery, low storage space, airplane mode started, shutdown, changes of the configuration, and so forth.
  - Application component callbacks.
  - User Interactions such as: view click, scroll, swipe, and so on.
  - Android [fragment](/configuration/integrations/fragment) lifecycle events.
  - [OkHttp](/configuration/integrations/okhttp) requests.
  - [Apollo](/configuration/integrations/apollo) requests.
  - [Timber logs](/configuration/integrations/timber).
  - [Navigation destination](/configuration/integrations/navigation) changes.
- [Release health](/product/releases/health), tracking crash-free users and sessions.
- [Attachments](/enriching-events/attachments) that can enrich your event by storing additional files, such as config or log files.
- [User Feedback](/user-feedback), providing the ability to collect user information when an event occurs.
- [Tracing](/product/dashboards/sentry-dashboards/) that can track:
    - Android activity transactions.
    - User interaction transactions such as: view click, scroll, swipe, and so on.
    - [Navigation transactions](/configuration/integrations/navigation).
    - Android [fragment spans](/configuration/integrations/fragment).
    - [Cold and warm app starts](/tracing/instrumentation/automatic-instrumentation/#app-start-instrumentation).
    - [Slow and frozen frames](/tracing/instrumentation/automatic-instrumentation/#slow-and-frozen-frames).
    - [OkHttp request spans](/configuration/integrations/okhttp).
    - [SQLite and Room query spans](/configuration/integrations/room-and-sqlite).
    - [File I/O spans](/configuration/integrations/file-io).
    - [Apollo request spans](/configuration/integrations/apollo).
    - Distributed tracing through [OkHttp](/configuration/integrations/okhttp) and [Apollo](/configuration/integrations/apollo) integrations.
- [Application Not Responding (ANR)](/configuration/app-not-respond), reported if the application is blocked for more than five seconds.
- [HTTP Client Errors](/configuration/integrations/okhttp/#http-client-errors).
- [Screenshot attachments for errors](/enriching-events/screenshots).
- [View Hierarchy attachments for errors](/enriching-events/viewhierarchy).
- Code samples provided in both Kotlin and Java (since the Android SDK uses both languages).
- A [sample application](https://github.com/getsentry/sentry-java/tree/main/sentry-samples/sentry-samples-android) for our Android users.
