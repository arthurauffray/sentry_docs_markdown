# Features


Learn about the features of Sentry's React Native SDK.


Sentry's React Native SDK enables automatic reporting of errors and exceptions, and identifies performance issues in your application. The below, is a list of features that are available as part of this SDK.

- Automatic Native Crash [Error Tracking](/product/issues/) (using both `sentry-cocoa` & `sentry-android`).
- Automatic detection of [Application Not Responding (ANR)](/platforms/android/configuration/app-not-respond) on Android and [App Hangs](/platforms/apple/guides/ios/configuration/app-hangs/) on iOS.
- Offline storage of events:
  - Android: Offline caching when a device is offline; we send a report once the application is restarted.
  - iOS: Offline caching when a device is unable to connect; we send a report once we receive another event.
- Events [enriched](/enriching-events/context/) with device data.
- [Source Context](/data-management/debug-files/source-context/) shows snippets of your code around the location of stack frames.
- [Autolinking](https://reactnative.dev/blog/2019/07/03/version-60#native-modules-are-now-autolinked).
- [Breadcrumbs](/enriching-events/breadcrumbs/) created for outgoing `http` request with XHR and Fetch; UI and system events; and console logs.
- [Release health](/product/releases/health/) tracks crash free users and sessions.
- [Tracing](/product/dashboards/sentry-dashboards/) creates transactions automatically for:
  - [App Start](/tracing/instrumentation/automatic-instrumentation/#app-start-instrumentation) time.
  - [Routing Instrumentation](/tracing/instrumentation/automatic-instrumentation/#enable-routing-instrumentation) (React Navigation v4 and above and React Native Navigation).
  - [XHR and Fetch](/tracing/instrumentation/automatic-instrumentation/#fetchxml-request-instrumentation) requests.
  - [User Interaction](/tracing/instrumentation/user-interaction-instrumentation/) events (touch, gesture).
  - [Slow and Frozen frames](/tracing/instrumentation/automatic-instrumentation/#slow-and-frozen-frames) tracking.
  - [Stall Tracking](/tracing/instrumentation/automatic-instrumentation/#stall-tracking) of the JavaScript loop.
  - [React Profiler](/tracing/instrumentation/automatic-instrumentation/#react-profiler) tracks React components.
- Under the hood the SDK relies on our [JavaScript SDK](/platforms/javascript/), which makes all functions available for JavaScript also available in this SDK.
- On Device symbolication for JavaScript (in Debug).
- [RAM bundle support](/manual-setup/ram-bundles/).
- [Hermes support](/manual-setup/hermes/).
- [Expo support](/manual-setup/expo/) out of the box.
- [Attachments](/enriching-events/attachments/) enrich your event by storing additional files, such as config or log files.
- [User Feedback](/user-feedback/) provides the ability to collect user information when an event occurs.
- [View Hierarchy](/enriching-events/viewhierarchy/) shows the structure of native components at the time an error occurred.
