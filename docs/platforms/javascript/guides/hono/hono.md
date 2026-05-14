# Hono


Learn how to set up Sentry in your Hono app and capture your first errors.


> **Beta:** This SDK is currently in **beta**. Beta features are still in progress and may have bugs.
> Please reach out on [GitHub](https://github.com/getsentry/sentry-javascript/issues/new/choose) if you have any feedback or concerns

The `@sentry/hono` SDK supports Hono 4+ across multiple runtimes: Cloudflare Workers, Node.js, and Bun. It works as Hono middleware, so you can drop it into your existing app with minimal setup.

**Are you using @hono/sentry?**

The community middleware `@hono/sentry` has been deprecated in favor of `@sentry/hono`, which provides better performance and more features. To migrate:

1. Uninstall `@hono/sentry` and `toucan-js`
2. Follow the install and configure steps below for your runtime
3. Replace the old middleware with the new `sentry()` middleware


<!-- Platform-specific content: getting-started-prerequisites -->


## Install

Choose the features you want to configure, and this guide will show you how:


**Want to learn more about these features?**


### Install the Sentry SDK


Install the `@sentry/hono` package:


```bash
npm install @sentry/hono
```

```bash
yarn add @sentry/hono
```

```bash
pnpm add @sentry/hono
```


### Install the Peer Dependency for Your Runtime


The SDK needs a runtime-specific peer dependency. Install the one that matches your environment and keep its version in sync with `@sentry/hono`. You won't import it directly, but it must be present in your project.


```bash
npm install @sentry/cloudflare
```

```bash
npm install @sentry/node
```

```bash
npm install @sentry/bun
```


### Install the Profiling Package (Node.js Only)


Profiling is only available for the Node.js runtime. Install the `@sentry/profiling-node` package:


```bash
npm install @sentry/profiling-node --save
```

```bash
yarn add @sentry/profiling-node
```

```bash
pnpm add @sentry/profiling-node
```


## Configure

**Cloudflare Workers: Enable Node.js Compatibility**


If you're deploying to Cloudflare Workers, set the `nodejs_compat` compatibility flag. The SDK needs `AsyncLocalStorage`, which requires this flag.


```jsonc {filename:wrangler.jsonc}
{
  "compatibility_flags": ["nodejs_compat"],
}
```

```toml {filename:wrangler.toml}
compatibility_flags = ["nodejs_compat"]
```


**Node.js: Initialize Sentry Before Your App**


Node.js requires Sentry to initialize before your application loads so it can instrument third-party libraries (like database clients). Create a separate initialization file:


```typescript

// 

// 

Sentry.init({
  dsn: "YOUR_DSN_HERE",

  // Adds request headers and IP for users, for more info visit:
  // https://docs.sentry.io/platforms/javascript/guides/hono/configuration/options/#sendDefaultPii
  sendDefaultPii: true,
  // 

  integrations: [nodeProfilingIntegration()],
  // 
  // 

  // Set tracesSampleRate to 1.0 to capture 100%
  // of spans for tracing.
  // We recommend adjusting this value in production
  // Learn more at
  // https://docs.sentry.io/platforms/javascript/guides/hono/configuration/options/#tracesSampleRate
  tracesSampleRate: 1.0,
  // 
  // 

  // Set profilesSampleRate relative to tracesSampleRate
  // Learn more at
  // https://docs.sentry.io/platforms/javascript/configuration/options/#profileSessionSampleRate
  profileSessionSampleRate: 1.0,
  // 
  // 

  // Enable logs to be sent to Sentry
  enableLogs: true,
  // 
});
```


Load this file with the `--import` flag when starting your app. You can also set this as an environment variable instead:


```bash
node --import ./instrument.mjs app.js
```

```bash
NODE_OPTIONS="--import ./instrument.mjs"
```


### Add the Sentry Middleware


Add the `sentry()` middleware as early as possible in your Hono app.

Before continuing, make sure you've completed the runtime-specific steps above: **Cloudflare Workers** users need to enable Node.js compatibility, and **Node.js** users need to create the instrument file. Since Node.js initializes Sentry in that file, the middleware doesn't take any options.


```typescript {filename:index.ts}


const app = new Hono();

app.use(
  sentry(app, {
    dsn: "YOUR_DSN_HERE",

    // Adds request headers and IP for users, for more info visit:
    // https://docs.sentry.io/platforms/javascript/guides/hono/configuration/options/#sendDefaultPii
    sendDefaultPii: true,
    // 

    // Set tracesSampleRate to 1.0 to capture 100%
    // of spans for tracing.
    tracesSampleRate: 1.0,
    // 
    // 

    // Enable logs to be sent to Sentry
    enableLogs: true,
    // 
  })
);

// Your routes here

export default app;
```

```typescript {filename:app.ts}


const app = new Hono();

app.use(sentry(app));

// Your routes here

serve(app);
```

```typescript {filename:index.ts}


const app = new Hono();

app.use(
  sentry(app, {
    dsn: "YOUR_DSN_HERE",

    // Adds request headers and IP for users, for more info visit:
    // https://docs.sentry.io/platforms/javascript/guides/hono/configuration/options/#sendDefaultPii
    sendDefaultPii: true,
    // 

    // Set tracesSampleRate to 1.0 to capture 100%
    // of spans for tracing.
    tracesSampleRate: 1.0,
    // 
    // 

    // Enable logs to be sent to Sentry
    enableLogs: true,
    // 
  })
);

// Your routes here

export default app;
```


**Cloudflare Workers: Accessing env from Worker Bindings**


To access environment variables from your Cloudflare Worker bindings (for example, to store the DSN as a secret), pass a callback instead of a plain options object. The function receives the Worker `env`:


```typescript


type Bindings = { SENTRY_DSN: string };

const app = new Hono<{ Bindings: Bindings }>();

app.use(sentry(app, (env) => ({ dsn: env.SENTRY_DSN })));

export default app;
```


### Report Unhandled Exceptions

By default, Sentry captures exceptions from Hono's `onError` handler, excluding errors with 3xx or 4xx status codes. No additional configuration is needed for this.

### Add Readable Stack Traces With Source Maps (Optional)

<!-- Platform-specific content: getting-started-sourcemaps-short-version -->


## Verify Your Setup

<!-- Platform-specific content: getting-started-verify -->


### View Captured Data in Sentry

Now, head over to your project on [Sentry.io](https://sentry.io/) to view the collected data (it takes a couple of moments for the data to appear).


**Need help locating the captured errors in your Sentry project?**


## Next Steps

At this point, you should have Sentry integrated into your Hono application and already be sending data to your Sentry project.

Now's a good time to customize your setup and look into more advanced topics:

- Explore [practical guides](/guides/) on what to monitor, log, track, and investigate after setup
- Learn how to [manually capture errors](/usage)
- Continue to [customize your configuration](/configuration)
- Get familiar with [Sentry's product features](/product) like tracing, insights, and alerts


- Find various topics in [Troubleshooting](/troubleshooting)
- [Get support](https://www.sentry.help/en/)
