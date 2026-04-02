# Swizzling


Learn which features use swizzling


The Cocoa SDK uses [swizzling](https://nshipster.com/method-swizzling/) to provide some features out of the box without boilerplate code. The following features use swizzling:

**macOS**

- [Breadcrumbs for touch events](/enriching-events/breadcrumbs/)
- [Auto instrumentation for HTTP requests](/tracing/instrumentation/automatic-instrumentation/#network-tracking)
- [Auto instrumentation for File I/O operations](/tracing/instrumentation/automatic-instrumentation/#file-io-tracing)
- [Auto instrumentation for Core Data operations](/tracing/instrumentation/automatic-instrumentation/#core-data-tracing)
- [Automatically added sentry-trace header to HTTP requests for distributed tracing](/tracing/trace-propagation/)
- [HTTP Client Errors](/configuration/http-client-errors/)

**iOS, tvOS and Catalyst**

- [Breadcrumbs for touch events and navigation with UIViewControllers](/enriching-events/breadcrumbs/)
- [Auto instrumentation for UIViewControllers](/tracing/instrumentation/automatic-instrumentation/#uiviewcontroller-tracing)
- [Auto instrumentation for HTTP requests](/tracing/instrumentation/automatic-instrumentation/#network-tracking)
- [Auto instrumentation for File I/O operations](/tracing/instrumentation/automatic-instrumentation/#file-io-tracing)
- [Auto instrumentation for Core Data operations](/tracing/instrumentation/automatic-instrumentation/#core-data-tracing)
- [Automatically added sentry-trace header to HTTP requests for distributed tracing](/tracing/trace-propagation/)
- [User interaction transactions for UI clicks](/tracing/instrumentation/automatic-instrumentation/#user-interaction-tracing)
- [HTTP Client Errors](/configuration/http-client-errors/)

Since Cocoa 7.5.0, you can opt out of swizzling using options. When you disable swizzling, the SDK disables the features above:


```swift
import Sentry

SentrySDK.start { options in
    options.dsn = "YOUR_DSN_HERE"
    options.enableSwizzling = false
}
```

```objc
@import Sentry;

[SentrySDK startWithConfigureOptions:^(SentryOptions *options) {
    options.dsn = @"YOUR_DSN_HERE";
    options.enableSwizzling = NO;
}];
```


## Deactivate Swizzling for Specific Classes

To deactivate swizzling for specific classes, you can use the option `swizzleClassNameExcludes`, which is available with Sentry Cocoa SDK version `8.23.0` and above. The SDK checks if the name of a class it intends to swizzle contains any class name configured using this option. For example, if you add `MyUIViewController` to this list, the Sentry Cocoa SDK excludes the following classes from swizzling:

- `YourApp.MyUIViewController`
- `YourApp.MyUIViewControllerA`
- `MyApp.MyUIViewController`


```swift
import Sentry

SentrySDK.start { options in
    options.swizzleClassNameExcludes = [
      "MyUIViewController",
    ]
}
```

```objc
@import Sentry;

[SentrySDK startWithConfigureOptions:^(SentryOptions *options) {
    options.swizzleClassNameExcludes = [NSSet setWithObjects:
      @"MyUIViewController",
      nil
    ];
}];
```
