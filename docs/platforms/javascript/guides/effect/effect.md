# Effect


Learn how to set up Sentry in your Effect application with first-class integration for tracing, logging, and metrics.


> **Note:** This SDK is currently in **ALPHA**. Alpha features are still in progress, may have bugs, and might include breaking changes.
> Please reach out on [GitHub](https://github.com/getsentry/sentry-javascript/issues/new/choose) if you have any feedback or concerns.

This guide will show you how to integrate Sentry into your [Effect](https://effect.website/) project using the `@sentry/effect` SDK.

<!-- Platform-specific content: getting-started-prerequisites -->


## Step 1: Install

Choose the features you want to configure, and this guide will show you how:


**Want to learn more about these features?**


### Install the Sentry SDK

```bash
npm install @sentry/effect --save
```

```bash
yarn add @sentry/effect
```

```bash
pnpm add @sentry/effect
```

## Step 2: Configure

The SDK provides an `effectLayer` that initializes Sentry. You can compose it with additional Effect layers to enable tracing, logging, and metrics.

### Server Usage

```typescript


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
  Layer.setTracer(Sentry.SentryEffectTracer),
  // 
  // 

  // Forward Effect logs to Sentry
  Logger.replace(Logger.defaultLogger, Sentry.SentryEffectLogger),
  // 
  // 

  // Forward Effect metrics to Sentry
  Sentry.SentryEffectMetricsLayer,
  // 
);

const MainLive = HttpLive.pipe(Layer.provide(SentryLive));

MainLive.pipe(Layer.launch, NodeRuntime.runMain);
```

### Client Usage

```typescript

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
  Layer.setTracer(Sentry.SentryEffectTracer),
  // 
  // 

  // Forward Effect logs to Sentry
  Logger.replace(Logger.defaultLogger, Sentry.SentryEffectLogger),
  // 
);

const MainLive = YourAppLayer.pipe(Layer.provide(SentryLive));
```

## Features

The SDK provides composable layers for Effect integration:


- **Tracing** via `Sentry.SentryEffectTracer`: Effect spans are automatically traced as Sentry spans with distributed tracing support


- **Logging** via `Sentry.SentryEffectLogger`: Effect logs are forwarded to Sentry (requires `enableLogs: true`)


- **Metrics** via `Sentry.SentryEffectMetricsLayer`: Effect metrics (counters, gauges, histograms) are sent to Sentry


## Step 3: Verify

Add a test error to verify your setup:

```typescript


const program = Effect.gen(function* () {
  yield* Effect.fail(new Error("Sentry Test Error"));
});

// Run with your layer that includes Sentry.effectLayer
```

Head over to your project on [Sentry.io](https://sentry.io) to view the collected data.


**Need help locating the captured errors in your Sentry project?**


## Next Steps

- Learn how to [manually capture errors](/platforms/javascript/guides/effect/usage/)
- Continue to [customize your configuration](/platforms/javascript/guides/effect/configuration/)
- Get familiar with [Sentry's product features](/product/) like tracing, insights, and alerts


- Find various topics in [Troubleshooting](/troubleshooting)
- [Get support](https://sentry.zendesk.com/hc/en-us/)
