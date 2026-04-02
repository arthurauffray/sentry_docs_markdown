# Apollo 2 Integration


Learn how to capture tracing information of the Apollo GraphQL client.


> **Note:** Capturing transactions requires that you first [set up tracing](/tracing/) if you haven't already.

Sentry Apollo integration provides the `SentryApolloInterceptor`, which creates a span for each outgoing HTTP request executed with an [Apollo Android](https://github.com/apollographql/apollo-android) GraphQL client.

> **Note:** This integration supports Apollo 2.x. For Apollo 3.x use our [Apollo 3 integration](/tracing/instrumentation/apollo3). For Apollo 4.x use our [Apollo 4 integration](/tracing/instrumentation/apollo4).

## Install

```xml
<dependency>
    <groupId>io.sentry</groupId>
    <artifactId>sentry-apollo</artifactId>
    <version>{{@inject packages.version('sentry.java.apollo', '5.2.0') }}</version>
</dependency>
```

```groovy
implementation 'io.sentry:sentry-apollo:{{@inject packages.version('sentry.java.apollo', '5.2.0') }}'
```

```scala
libraryDependencies += "io.sentry" % "sentry-apollo" % "{{@inject packages.version('sentry.java.apollo', '5.2.0') }}"
```

For other dependency managers, see the [central Maven repository](https://search.maven.org/artifact/io.sentry/sentry-apollo).

## Configure

Add `SentryApolloInterceptor` to Apollo builder:

```java


ApolloClient apollo = ApolloClient.builder()
    .serverUrl("https://your-api-host/")
    .addApplicationInterceptor(new SentryApolloInterceptor())
    .build();
```

```kotlin
import com.apollographql.apollo.ApolloClient
import io.sentry.apollo.SentryApolloInterceptor

val apollo = ApolloClient.builder()
    .serverUrl("https://your-api-host/")
    .addApplicationInterceptor(SentryApolloInterceptor())
    .build()
```

Apollo Android is built with Kotlin coroutines. This means that `SentryApolloInterceptor` can be used with Java using only Global Hub Mode (single Hub used by all threads), with Kotlin using single Hub mode, or with [Sentry's coroutines support](/enriching-events/scopes/#kotlin-coroutines).

## Using With Java

Configure Global Hub Mode:

```java

Sentry.init(options -> {
  ..
}, true)
```

> **Note:** In Global Hub Mode, all threads use the same Hub.

## Using With Kotlin Coroutines

To make sure that a coroutine has access to the correct Sentry context, an instance of `SentryContext` must be provided when launching a coroutine.

```kotlin
import io.sentry.kotlin.SentryContext
import com.apollographql.apollo.exception.ApolloException
import kotlinx.coroutines.launch

launch(SentryContext()) {
  val response = try {
    apollo.query(..).toDeferred().await()
  } catch (e: ApolloException) {
    // handle protocol errors
    return@launch
  }
}
```

## Modify or Drop Spans

Spans created around requests can be modified or dropped using `SentryApolloInterceptor.BeforeSpanCallback` passed to `SentryApolloInterceptor`:

```java


ApolloClient apollo = ApolloClient.builder()
    .serverUrl("https://your-api-host/")
    .addApplicationInterceptor(new SentryApolloInterceptor(
      (span, request, response) -> {
        if ("aQuery".equals(request.operation.name().name())) {
          span.setTag("tag-name", "tag-value");
        }
        return span;
      }
    ))
    .build();
```

```kotlin
import com.apollographql.apollo.ApolloClient
import com.apollographql.apollo.interceptor.ApolloInterceptor.InterceptorRequest
import com.apollographql.apollo.interceptor.ApolloInterceptor.InterceptorResponse
import io.sentry.ISpan
import io.sentry.apollo.SentryApolloInterceptor
import io.sentry.apollo.SentryApolloInterceptor.BeforeSpanCallback

val apollo = ApolloClient.builder()
    .serverUrl("https://your-api-host/")
    .addApplicationInterceptor(
        SentryApolloInterceptor(object : BeforeSpanCallback {
            override fun execute(span: ISpan, request: InterceptorRequest, response: InterceptorResponse?): ISpan {
                if ("aQuery" == request.operation.name().name()) {
                    span.setTag("tag-key", "tag-value")
                }
                return span
            }
        })
    )
    .build()
```
