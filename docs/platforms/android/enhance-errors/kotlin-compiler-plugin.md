# Kotlin Compiler Plugin


Learn about using the Sentry Kotlin Compiler Plugin.


The [Sentry Kotlin Compiler Plugin](https://github.com/getsentry/sentry-android-gradle-plugin) is an addition to the Sentry Android Gradle plugin and offers improvements to existing SDK features. As of now the main focus of the plugin is to improve apps which utilize Jetpack Compose by automatically tagging `@Composable` functions.

- [View Hierarchy](/enriching-events/viewhierarchy)
- [User Interaction Tracing](/tracing/instrumentation/automatic-instrumentation/#user-interaction-instrumentation)

> **Note:** The minimum supported Kotlin version is `1.8.20`.

## How it works

Given a `@Composable` function:

```kotlin
@Composable
fun LoginScreen() {
    Column() {
        // ...
    }
}
```

The Sentry Kotlin Compiler Plugin will transform it into the following:

```kotlin
@Composable
fun LoginScreen() {
    Column(modifier = Modifier.sentryTag("LoginScreen")) {
        // ...
    }
}
```

## Setup

### Install the Compiler Plugin

Kotlin Compiler plugins are executed during compilation and thus need to be applied to _every_ relevant Gradle module. Add the following to e.g. your `app/build.gradle`:

```groovy
plugins {
  id "io.sentry.kotlin.compiler.gradle" version "{{@inject packages.version('sentry.kotlin.compiler-plugin', '3.7.0') }}"
}
```

```kotlin
plugins {
  id("io.sentry.kotlin.compiler.gradle") version "{{@inject packages.version('sentry.kotlin.compiler-plugin', '3.7.0') }}"
}
```

### Add the Runtime Dependency

The runtime dependency is required as well, otherwise the Compiler Plugin will not be able to apply any changes. Add the following to _every_ relevant `build.gradle` module. If you are using the Sentry Android Gradle Plugin, this is already done for you for the `app` module.

```kotlin
implementation("io.sentry:sentry-compose-android:{{@inject packages.version('sentry.java.android', '8.1.0') }}")
```

### Configuration

As of now no additional steps are necessary. Checkout the docs for [View Hierarchy](/enriching-events/viewhierarchy) and [User Interaction Tracing](/tracing/instrumentation/automatic-instrumentation/#user-interaction-instrumentation) to see which features the Sentry Kotlin Compiler Plugin improves.
