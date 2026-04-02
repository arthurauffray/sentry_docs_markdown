# HTTP Client Errors


This feature, once enabled, automatically captures HTTP client errors, like bad response codes, as error events and reports them to Sentry


Once enabled, this feature automatically captures HTTP client errors, like bad response codes, as error events and reports them to Sentry. The error event will contain the `request` and `response` data, such as `url`, `status_code`, and so on. Depending on your HTTP request setup, it can happen that the stacktrace of these events doesn't pinpoint the exact location of the HTTP request in your code. If that's the case, you can look at the HTTP request info of the issue, which contains things like URL and HTTP headers.


Since 8.0.0, this feature has been enabled by default. To disable it:


```swift
import Sentry

SentrySDK.start { options in
    options.dsn = "YOUR_DSN_HERE"
    options.enableCaptureFailedRequests = false
}
```

```objc
@import Sentry;

[SentrySDK startWithConfigureOptions:^(SentryOptions *options) {
    options.dsn = @"YOUR_DSN_HERE";
    options.enableCaptureFailedRequests = NO;
}];
```

By default, only HTTP client errors with a response code between `500` and `599` are captured as error events, but you can change this behavior by setting the `failedRequestStatusCodes` option:


```swift
import Sentry

SentrySDK.start { options in
    options.dsn = "YOUR_DSN_HERE"
    let httpStatusCodeRange = HttpStatusCodeRange(min: 400, max: 599)
    options.failedRequestStatusCodes = [ httpStatusCodeRange ]
}
```

```objc
@import Sentry;

[SentrySDK startWithConfigureOptions:^(SentryOptions *options) {
    options.dsn = @"YOUR_DSN_HERE";
    SentryHttpStatusCodeRange *httpStatusCodeRange =
            [[SentryHttpStatusCodeRange alloc] initWithMin:400 max:599];
    options.failedRequestStatusCodes = @[ httpStatusCodeRange ];
}];
```

HTTP client errors from every target (`.*` regular expression) are automatically captured, but you can change this behavior by setting the `failedRequestTargets` option with either a regular expression or a plain `String`. A plain string must contain at least one of the items from the list. Plain strings don't have to be full matches, meaning the URL of a request is matched when it contains a string provided through the option:


```swift
import Sentry

SentrySDK.start { options in
    options.dsn = "YOUR_DSN_HERE"
    options.failedRequestTargets = [ "www.example.com" ]
}
```

```objc
@import Sentry;

[SentrySDK startWithConfigureOptions:^(SentryOptions *options) {
    options.dsn = @"YOUR_DSN_HERE";
    options.failedRequestTargets = @[ @"www.example.com" ];
}];
```

### GraphQL Operation Tracking

When the [`enableGraphQLOperationTracking`](/configuration/options/#enableGraphQLOperationTracking) option is enabled (disabled by default), the SDK extracts the GraphQL operation name from HTTP requests that have `Content-Type: application/json` and contain a JSON body with an `operationName` field. The operation name is then included in the error event's context as `graphql.operation_name`, making it easier to identify which GraphQL operation failed. Learn more in the [GraphQL Operation Tracking](/configuration/graphql-operation-tracking/) documentation.

```swift
import Sentry

SentrySDK.start { options in
    options.dsn = "YOUR_DSN_HERE"
    options.enableGraphQLOperationTracking = true
}
```

```objc
@import Sentry;

[SentrySDK startWithConfigureOptions:^(SentryOptions *options) {
    options.dsn = @"YOUR_DSN_HERE";
    options.enableGraphQLOperationTracking = YES;
}];
```

When enabled, GraphQL operation names are also added to HTTP breadcrumbs as `graphql_operation_name` (when network breadcrumbs are enabled).

Error events may contain PII data, such as `Headers` and `Cookies`. Sentry already does data scrubbing by default, but you can scrub any data before it is sent. Learn more in [Scrubbing Sensitive Data](/platforms/apple/guides/ios/data-management/sensitive-data/).

These events are searchable and you can set alerts on them if you use the `http.url` and `http.status_code` properties. Learn more in our full [Searchable Properties](/concepts/search/searchable-properties/) documentation.

### Customize or Drop the Error Event

The captured error event can be customized or dropped with a `beforeSend`:


```swift
import Sentry

SentrySDK.start { options in
    options.dsn = "YOUR_DSN_HERE"
    options.beforeSend = { event in
        // modify event here or return nil to discard the event
        return event
    }
}
```

```objc
@import Sentry;

[SentrySDK startWithConfigureOptions:^(SentryOptions *options) {
    options.dsn = @"YOUR_DSN_HERE";
    options.beforeSend = ^SentryEvent * _Nullable(SentryEvent * _Nonnull event) {
        // modify event here or return nil to discard the event
        return event;
    }
}];
```
