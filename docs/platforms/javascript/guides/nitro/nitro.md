# Nitro


Learn how to set up Sentry in your Nitro app to capture errors and monitor performance.


> **Note:** This SDK is currently in **BETA**. Beta features are still in progress and may have bugs. Please reach out on [GitHub](https://github.com/getsentry/sentry-javascript/issues/new/choose) if you have any feedback or concerns.

## Prerequisites

You need:

- A Sentry [account](https://sentry.io/signup/) and [project](/product/projects/)
- A Nitro application (`3.0.260415-beta` or newer)
- Node.js 18.19.0+


## Install

Choose the features you want to configure, and this guide will show you how:


**Want to learn more about these features?**


### Install the Sentry SDK


Run the command for your preferred package manager to add the Sentry SDK to your application:


```bash
npm install @sentry/nitro --save
```

```bash
yarn add @sentry/nitro
```

```bash
pnpm add @sentry/nitro
```


## Configure

The Nitro SDK is configured in two places: a build-time wrapper that registers a Nitro module, and a runtime file that initializes the SDK before your server starts.

### Configure the Nitro Build


Wrap your Nitro config with `withSentryConfig` so the Sentry module is registered during the build. Provide your auth token, organization, and project slugs so that source maps are automatically uploaded during production builds.


```bash
SENTRY_AUTH_TOKEN=___ORG_AUTH_TOKEN___
```

```typescript {filename: nitro.config.ts}


const config = defineNitroConfig({
  // your Nitro options...
});

export default withSentryConfig(config, {
  org: "YOUR_ORG",
  project: "YOUR_PROJECT",
  authToken: process.env.SENTRY_AUTH_TOKEN,
});
```

```typescript {filename: vite.config.ts}


export default defineConfig({
  plugins: [
    nitro(
      withSentryConfig(
        {
          // your Nitro options...
        },
        {
          org: "YOUR_ORG",
          project: "YOUR_PROJECT",
          authToken: process.env.SENTRY_AUTH_TOKEN,
        }
      )
    ),
  ],
});
```


### Initialize the Sentry SDK


Create an `instrument.mjs` file in your project root:


```javascript

Sentry.init({
  dsn: "YOUR_DSN_HERE",
  // Adds request headers and IP for users, for more info visit:
  // https://docs.sentry.io/platforms/javascript/guides/nitro/configuration/options/#sendDefaultPii
  sendDefaultPii: true,
  // 

  // Set tracesSampleRate to 1.0 to capture 100%
  // of transactions for tracing.
  // We recommend adjusting this value in production
  // Learn more at
  // https://docs.sentry.io/platforms/javascript/guides/nitro/configuration/options/#tracesSampleRate
  tracesSampleRate: 1.0,
  // 
  // 

  // Enable logs to be sent to Sentry
  enableLogs: true,
  // 
});
```


### Source Maps

By default, `withSentryConfig` generates hidden source maps, uploads them to Sentry, and deletes the `.map` files after the build. This gives you readable stack traces in Sentry without shipping source maps to production. If you already set `sourcemap` in your Nitro config, the SDK respects your setting.

### Run Your Application


Load the instrumentation file with Node's `--import` flag before any Nitro command. This works for `nitro dev`, `nitro preview`, and your production start script:


```json
{
  "scripts": {
    "dev": "NODE_OPTIONS='--import ./instrument.mjs' nitro dev",
    "preview": "NODE_OPTIONS='--import ./instrument.mjs' nitro preview",
    "start": "NODE_OPTIONS='--import ./instrument.mjs' node .output/server/index.mjs"
  }
}
```


## Verify Your Setup

Let's test your setup and confirm that Sentry is working correctly and sending data to your Sentry project.

### Issues


Add a test route that throws an error, then open `/debug-sentry` in your browser (or `curl` it) to trigger the error:


```javascript

export default defineHandler(() => {
  throw new Error("My first Sentry error!");
});
```


### Tracing


To verify tracing, add a handler that starts a manual span:


```javascript


export default defineHandler(async () => {
  await Sentry.startSpan(
    {
      op: "test",
      name: "My First Test Transaction",
    },
    async () => {
      await new Promise((resolve) => setTimeout(resolve, 100));
      throw new Error("My first Sentry error!");
    }
  );
});
```


### Logs 


To verify that Sentry catches your logs, add some log statements to your application:


```javascript
Sentry.logger.info("User example action completed");

Sentry.logger.warn("Slow operation detected", {
  operation: "data_fetch",
  duration: 3500,
});

Sentry.logger.error("Validation failed", {
  field: "email",
  reason: "Invalid email",
});
```


### View Captured Data in Sentry

Finally, head over to your project on [Sentry.io](https://sentry.io/) to view the collected data (it takes a couple of moments for the data to appear).


**Need help locating the captured errors in your Sentry project?**


## Features

### Automatic Error Capturing

The SDK registers a Nitro `error` hook that captures unhandled errors from route handlers and middleware. `HTTPError`s with 3xx or 4xx status codes are skipped.

To disable the built-in error hook, set `enableNitroErrorHandler: false` in `Sentry.init`:

```javascript
Sentry.init({
  dsn: "YOUR_DSN_HERE",
  enableNitroErrorHandler: false,
});
```

### Automatic Tracing

The SDK creates transactions for incoming requests using Nitro's tracing channels (`h3.request` and `srvx.request`). `withSentryConfig` enables `tracingChannel: true` on your Nitro config automatically.

- Root request spans use `op: 'http.server'` with parameterized route names (e.g. `GET /users/:id`)
- Middleware spans use `op: 'middleware.nitro'`
- Path parameters are attached as `url.path.parameter.<key>` attributes
- 3xx/4xx `HTTPError`s do not mark the span as errored

### Distributed Tracing

The SDK appends `sentry-trace` and `baggage` values to `Server-Timing` response headers so the browser SDK can link pageload traces to their server trace. Incoming `sentry-trace` and `baggage` headers are honored by the underlying `@sentry/node` SDK. No additional configuration needed.

### Manual Spans

You can create manual spans inside your route handlers:

```javascript


export default defineHandler(() => {
  return Sentry.startSpan({ name: "process-payment" }, () => {
    // ... your code
  });
});
```

## Runtime Behavior

The SDK is a wrapper around `@sentry/node` and re-exports its full API. All Node.js instrumentation from `@sentry/node` (HTTP clients, databases, etc.) works out of the box, and the Nitro-specific tracing channels add parameterized routes and middleware spans on top.

## Next Steps

- Explore [practical guides](/guides/) on what to monitor, log, track, and investigate after setup
- Learn how to [manually capture errors](/usage)
- Continue to [customize your configuration](/configuration)
- Get familiar with [Sentry's product features](/product) like tracing, insights, and alerts


- Find various topics in [Troubleshooting](/troubleshooting)
- [Get support](https://www.sentry.help/en/)
