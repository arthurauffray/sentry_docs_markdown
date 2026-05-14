# Effect


Learn how to set up and configure Sentry in your Effect application, capture your first errors, and view them in Sentry.


> **Important:** This SDK is currently in **ALPHA**. Alpha features are still in progress, may have bugs, and might include breaking changes.
> Please reach out on [GitHub](https://github.com/getsentry/sentry-javascript/issues/new/choose) if you have any feedback or concerns.

This guide will show you how to integrate Sentry into your [Effect](https://effect.website/) project using the `@sentry/effect` SDK.

`@sentry/effect` supports **Effect v3** and **Effect v4**. The integration automatically detects which version you have installed, but the `Tracer` and `Logger` layer APIs differ between major versions. Make sure to follow the correct code snippets for your version below.

<!-- Platform-specific content: getting-started-prerequisites -->


## Install

Choose the features you want to configure, and this guide will show you how:


**Want to learn more about these features?**


### Install the Sentry SDK


Run the command for your preferred package manager to add the Sentry SDK to your application.


```bash
npm install @sentry/effect --save
```

```bash
yarn add @sentry/effect
```

```bash
pnpm add @sentry/effect
```


## Configure

The SDK provides an `effectLayer` that initializes Sentry. You can compose it with additional Effect layers to enable tracing, logging, and metrics. The `effectLayer`, `SentryEffectTracer`, `SentryEffectLogger`, and `SentryEffectMetricsLayer` exports are the same for Effect v3 and v4. The only difference between versions is how you compose layers for tracing and logging, which is covered in the snippets below.

### Effect v3


_Available since version 10.44.0._

- Node: Provide `SentryLive` before launching your HTTP layer (for example, with `NodeRuntime`).
- Browser: Provide `SentryLive` to your app layer.

In both cases, use `Layer.setTracer` to configure tracing and `Logger.replace` to configure logging.


```typescript {filename: main.ts}


// 

// 


const SentryLive = Layer.mergeAll(
  Sentry.effectLayer({
    dsn: "YOUR_DSN_HERE",
    // 

    // Set tracesSampleRate to 1.0 to capture 100%
    // of transactions for tracing.
    // We recommend adjusting this value in production.
    // Learn more at
    // https://docs.sentry.io/platforms/javascript/configuration/options/#traces-sample-rate
    tracesSampleRate: 1.0,
    // 
    // 

    // Enable logs to be sent to Sentry
    enableLogs: true,
    // 
  }),
  // 

  // Enable Effect tracing
  Layer.setTracer(Sentry.SentryEffectTracer),
  // 
  // 

  // Forward Effect logs to Sentry
  Logger.replace(Logger.defaultLogger, Sentry.SentryEffectLogger),
  // 
  // 

  // Forward Effect metrics to Sentry
  Sentry.SentryEffectMetricsLayer
  // 
);

const MainLive = HttpLive.pipe(Layer.provide(SentryLive));

MainLive.pipe(Layer.launch, NodeRuntime.runMain);
```

```typescript {filename: main.ts}

// 

// 

const SentryLive = Layer.mergeAll(
  Sentry.effectLayer({
    dsn: "YOUR_DSN_HERE",
    // 

    // Set tracesSampleRate to 1.0 to capture 100%
    // of transactions for tracing.
    // We recommend adjusting this value in production.
    // Learn more at
    // https://docs.sentry.io/platforms/javascript/configuration/options/#traces-sample-rate
    tracesSampleRate: 1.0,
    integrations: [Sentry.browserTracingIntegration()],
    // 
    // 

    // Enable logs to be sent to Sentry
    enableLogs: true,
    // 
  }),
  // 

  // Enable Effect tracing for the browser
  Layer.setTracer(Sentry.SentryEffectTracer),
  // 
  // 

  // Forward Effect logs to Sentry
  Logger.replace(Logger.defaultLogger, Sentry.SentryEffectLogger)
  // 
);

const MainLive = YourAppLayer.pipe(Layer.provide(SentryLive));
```


### Effect v4


_Available since version 10.50.0._

Effect v4 changes how you install the default `Tracer` and `Logger` services. Use `Layer.succeed(Tracer.Tracer, …)` plus `Logger.layer([…])`.


```typescript {filename: main.ts}


// 

// 

// 

// 

const SentryLive = Layer.mergeAll(
  Sentry.effectLayer({
    dsn: "YOUR_DSN_HERE",
    // 

    // Set tracesSampleRate to 1.0 to capture 100%
    // of transactions for tracing.
    // We recommend adjusting this value in production.
    tracesSampleRate: 1.0,
    // 
    // 

    // Enable logs to be sent to Sentry
    enableLogs: true,
    // 
  }),
  // 

  // Enable Effect tracing
  Layer.succeed(Tracer.Tracer, Sentry.SentryEffectTracer),
  // 
  // 

  // Forward Effect logs to Sentry
  Logger.layer([Sentry.SentryEffectLogger]),
  // 
  // 

  // Forward Effect metrics to Sentry
  Sentry.SentryEffectMetricsLayer
  // 
);

const MainLive = HttpLive.pipe(Layer.provide(SentryLive));

MainLive.pipe(Layer.launch, NodeRuntime.runMain);
```

```typescript {filename: main.ts}

// 

// 

// 

// 

const SentryLive = Layer.mergeAll(
  Sentry.effectLayer({
    dsn: "YOUR_DSN_HERE",
    // 

    // Set tracesSampleRate to 1.0 to capture 100%
    // of transactions for tracing.
    // We recommend adjusting this value in production.
    tracesSampleRate: 1.0,
    integrations: [Sentry.browserTracingIntegration()],
    // 
    // 

    // Enable logs to be sent to Sentry
    enableLogs: true,
    // 
  }),
  // 

  // Enable Effect tracing
  Layer.succeed(Tracer.Tracer, Sentry.SentryEffectTracer),
  // 
  // 

  // Forward Effect logs to Sentry
  Logger.layer([Sentry.SentryEffectLogger])
  // 
);

const MainLive = YourAppLayer.pipe(Layer.provide(SentryLive));
```


### Add Readable Stack Traces With Source Maps (Optional)

<!-- Platform-specific content: getting-started-sourcemaps-short-version -->


## Verify

Let's test your setup and confirm that Sentry is working correctly and sending data to your Sentry project.

### Issues


To verify that Sentry captures errors and creates issues in your Sentry project, add a test error:


```typescript


const program = Effect.gen(function* () {
  yield* Effect.fail(new Error("Sentry Test Error"));
});

// Run with your layer that includes Sentry.effectLayer
```


### Tracing


To test your tracing configuration, update the previous code snippet to create a custom span:


```typescript


const program = Effect.gen(function* () {
  yield* Effect.gen(function* () {
    // Simulate some work
    yield* Effect.sleep("100 millis");
    yield* Effect.fail(new Error("Sentry Test Error"));
  }).pipe(
    Effect.withSpan("My First Test Transaction", {
      attributes: { op: "test" },
    })
  );
});
```


### Logs 


To verify that Sentry catches your logs, add some log statements to your application:


```typescript


const program = Effect.gen(function* () {
  yield* Effect.log("User example action completed");

  yield* Effect.logWarning("Slow operation detected").pipe(
    Effect.annotateLogs({
      operation: "data_fetch",
      duration: "3500ms",
    })
  );

  yield* Effect.logError("Validation failed").pipe(
    Effect.annotateLogs({
      field: "email",
      reason: "Invalid email",
    })
  );
});
```


### View Captured Data in Sentry

Now, head over to your project on [Sentry.io](https://sentry.io/) to view the collected data (it takes a couple of moments for the data to appear).


**Need help locating the captured errors in your Sentry project?**


## Next Steps

- Explore [practical guides](/guides/) on what to monitor, log, track, and investigate after setup
- Learn how to [manually capture errors](/platforms/javascript/guides/effect/usage/)
- Continue to [customize your configuration](/platforms/javascript/guides/effect/configuration/)
- Get familiar with [Sentry's product features](/product/) like tracing, insights, and alerts


- Find various topics in [Troubleshooting](/troubleshooting)
- [Get support](https://www.sentry.help/en/)
