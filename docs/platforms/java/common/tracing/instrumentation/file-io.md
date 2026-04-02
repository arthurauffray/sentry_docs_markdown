# File I/O Integration


Learn how to capture tracing information from file I/O operations.


> **Note:** Capturing transactions requires that you first [set up tracing](/tracing/) if you haven't already.

Sentry file I/O integration provides the `SentryFileInputStream`/`SentryFileOutputStream` and `SentryFileReader`/`SentryFileWriter`, which create a span for each File read/write operation.

### Install

The file I/O Integration is available under the core Java SDK package.

```xml
<dependency>
    <groupId>io.sentry</groupId>
    <artifactId>sentry</artifactId>
    <version>{{@inject packages.version('sentry.java', '4.2.0') }}</version>
</dependency>
```

```groovy
implementation 'io.sentry:sentry:{{@inject packages.version('sentry.java', '4.2.0') }}'
```

```scala
libraryDependencies += "io.sentry" % "sentry" % "{{@inject packages.version('sentry.java', '4.2.0') }}"
```

For other dependency managers, see the [central Maven repository](https://search.maven.org/artifact/io.sentry/sentry).

### Configure

<!-- Platform-specific content: performance/file-io-instrumentation -->
