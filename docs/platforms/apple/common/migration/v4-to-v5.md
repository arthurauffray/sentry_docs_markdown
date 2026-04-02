# Upgrade from 4.x to 5.x


Learn about migrating from Sentry Cocoa SDK 4.x to 5.x.


The samples below illustrate how the SDK works:

## Initialization

Example in 4.x:


```swift
do {
    Client.shared = try Client(dsn: "YOUR_DSN_HERE")
    try Client.shared?.startCrashHandler()
} catch let error {
    print("\(error)")
}
```

```objc
NSError *error = nil;
SentryClient *client = [[SentryClient alloc] initWithDsn:@"YOUR_DSN_HERE" didFailWithError:&error];
SentryClient.sharedClient = client;
[SentryClient.sharedClient startCrashHandlerWithError:&error];
if (nil != error) {
    NSLog(@"%@", error);
}
```

Example in 5.x:


```swift
SentrySDK.start(options: [
    "dsn": "YOUR_DSN_HERE",
    "debug": true
])
```

```objc
[SentrySDK startWithOptions:@{
    @"dsn": @"YOUR_DSN_HERE",
    @"debug": @(YES)
}];
```

## Add Breadcrumb

Example in 4.x:`

```swift
Client.shared?.breadcrumbs.add(Breadcrumb(level: .info, category: "test"))
```

```objc
[SentryClient.sharedClient.breadcrumbs addBreadcrumb:[[SentryBreadcrumb alloc] initWithLevel:kSentrySeverityInfo category:@"test"]];
```

Example in 5.x:

```swift
SentrySDK.addBreadcrumb(Breadcrumb(level: .info, category: "test"))
```

```objc
[SentrySDK addBreadcrumb:[[SentryBreadcrumb alloc] initWithLevel:kSentrySeverityInfo category:@"test"]];
```

## CaptureMessage with tags/environment/extra

Example in 4.x:

```swift
let event = Event(level: .debug)
event.message = "Test Message"
event.environment = "staging"
event.extra = ["ios": true]
Client.shared?.send(event: event)
```

```objc
SentryEvent *event = [[SentryEvent alloc] initWithLevel:kSentrySeverityDebug];
event.message = @"Test Message";
event.environment = @"staging";
event.extra = @{@"ios": @(YES)};
[SentryClient.sharedClient sendEvent:event withCompletionHandler:nil];
```

Example in 5.x:

```swift
SentrySDK.capture(message: "Test Message") { (scope) in
    scope.setEnvironment("staging")
    scope.setExtras(["ios": true])
    let u = Sentry.User(userId: "1")
    u.email = "tony@example.com"
    scope.setUser(u)
}
```

```objc
[SentrySDK captureMessage:@"Test Message" withScopeBlock:^(SentryScope * _Nonnull scope) {
    [scope setEnvironment:@"staging"];
    [scope setExtras:@{@"ios": @(YES)}];
    SentryUser *user = [[SentryUser alloc] initWithUserId:@"1"];
    user.email = @"tony@example.com";
    [scope setUser:user];
}];
```

## setUser

Example in 4.x:

```swift
let u = User(userId: "1")
u.email = "tony@example.com"
Client.shared?.user = user
```

```objc
SentryUser *user = [[SentryUser alloc] initWithUserId:@"1"];
user.email = @"tony@example.com";
SentryClient.sharedClient.user = user;
```

Example in 5.x:

```swift
let u = Sentry.User(userId: "1")
u.email = "tony@example.com"
SentrySDK.setUser(u)
```

```objc
SentryUser *user = [[SentryUser alloc] initWithUserId:@"1"];
user.email = @"tony@example.com";
[SentrySDK setUser:user];
```
