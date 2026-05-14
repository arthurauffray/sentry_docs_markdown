# Hydrogen with React Router


Learn how to instrument your Hydrogen app on Shopify Oxygen and capture your first errors and traces.


> **Note:** This guide applies to Hydrogen versions **2025.5.0 and later** that use React Router 7 (framework mode). For older versions of Hydrogen that use Remix v2, see our [Remix on Cloudflare guide](/platforms/javascript/guides/cloudflare/frameworks/hydrogen-remix/).

## Prerequisites

You need:

- A Sentry [account](https://sentry.io/signup/) and [project](/product/projects/)
- Your Hydrogen application (v2025.5.0+), you want to host on Shopify Oxygen


## Install

Choose the features you want to configure, and this guide will show you how:


**Want to learn more about these features?**


### Install the Sentry SDK


Run the command for your preferred package manager to add the React Router and Cloudflare SDK:


```bash
npm install @sentry/react-router @sentry/cloudflare --save
```

```bash
yarn add @sentry/react-router @sentry/cloudflare
```

```bash
pnpm add @sentry/react-router @sentry/cloudflare
```


## Configure

### Configure Client-side Sentry


Initialize Sentry in your `entry.client.tsx` file.

The `sentryOnError` handler integrates with React Router's [`onError` hook](https://reactrouter.com/how-to/error-reporting) to automatically capture and report client-side errors to Sentry.


```tsx


Sentry.init({
  dsn: "YOUR_DSN_HERE",

  // Adds request headers and IP for users, for more info visit:
  // https://docs.sentry.io/platforms/javascript/guides/react-router/configuration/options/#sendDefaultPii
  sendDefaultPii: true,

  integrations: [
    // 
    // Registers and configures the Tracing integration,
    // which automatically instruments your application to monitor its
    // performance, including custom React Router routing instrumentation
    Sentry.reactRouterTracingIntegration(),
    // 
    // -replay
    // Registers the Replay integration,
    // which automatically captures Session Replays
    Sentry.replayIntegration(),
    // -replay
    // -feedback
    Sentry.feedbackIntegration({
      // Additional SDK configuration goes in here, for example:
      colorScheme: "system",
    }),
    // -feedback
  ],
  // 

  // Enable logs to be sent to Sentry
  enableLogs: true,
  // 
  // 

  // Set tracesSampleRate to 1.0 to capture 100%
  // of transactions for tracing.
  // We recommend adjusting this value in production
  // Learn more at
  // https://docs.sentry.io/platforms/javascript/guides/react-router/configuration/options/#traces-sample-rate
  tracesSampleRate: 1.0,
  // 
  // -replay

  // Capture Replay for 10% of all sessions,
  // plus 100% of sessions with an error
  // Learn more at
  // https://docs.sentry.io/platforms/javascript/guides/react-router/session-replay/configuration/#general-integration-configuration
  replaysSessionSampleRate: 0.1,
  replaysOnErrorSampleRate: 1.0,
  // -replay
});

startTransition(() => {
  hydrateRoot(
    document,
    
      
    
  );
});
```


### Configure Server-side Sentry


First, create an `instrument.server.mjs` file to initialize Sentry on the server:


```js

Sentry.init({
  dsn: "YOUR_DSN_HERE",

  // Adds request headers and IP for users, for more info visit:
  // https://docs.sentry.io/platforms/javascript/guides/react-router/configuration/options/#sendDefaultPii
  sendDefaultPii: true,
  // 

  // Enable logs to be sent to Sentry
  enableLogs: true,
  // 
  // 

  // Set tracesSampleRate to 1.0 to capture 100%
  // of transactions for tracing.
  // We recommend adjusting this value in production
  // Learn more at
  // https://docs.sentry.io/platforms/javascript/guides/react-router/configuration/options/#tracesSampleRate
  tracesSampleRate: 1.0,
  // 
});
```


Next, update your `server.ts` file to use the `wrapRequestHandler` method from `@sentry/cloudflare`:


```ts

// ...other imports

/**
 * Export a fetch handler in module format.
 */
export default {
  async fetch(
    request: Request,
    env: Env,
    executionContext: ExecutionContext
  ): Promise {
    return wrapRequestHandler(
      {
        options: {
          dsn: "YOUR_DSN_HERE",
          // 
          tracesSampleRate: 1.0,
          // 
          // 
          enableLogs: true,
          // 
          sendDefaultPii: true,
        },
        request: request as any,
        context: executionContext,
      },
      async () => {
        // Your existing Hydrogen server logic
        const handleRequest = createRequestHandler({
          // @ts-ignore
          build: await import("virtual:react-router/server-build"),
          mode: process.env.NODE_ENV,
          getLoadContext: (): AppLoadContext => ({
            // your load context
          }),
        });

        return handleRequest(request);
      }
    );
  },
};
```


### Enable Distributed Tracing


Update your `entry.server.tsx` file to inject trace meta tags:


```tsx


async function handleRequest(
  request: Request,
  responseStatusCode: number,
  responseHeaders: Headers,
  reactRouterContext: EntryContext
) {
  const body = Sentry.injectTraceMetaTags(
    await renderToReadableStream(
      ,
      {
        signal: request.signal,
      }
    )
  );

  responseHeaders.set("Content-Type", "text/html");

  return new Response(body, {
    headers: responseHeaders,
    status: responseStatusCode,
  });
}

export const handleError: HandleErrorFunction = (error, { request }) => {
  // React Router may abort some interrupted requests, don't log those
  if (!request.signal.aborted) {
    Sentry.captureException(error);
    console.error(error);
  }
};

export default Sentry.wrapSentryHandleRequest(handleRequest);
```


### Add Readable Stack Traces With Source Maps (Optional)


The stack traces in your Sentry errors probably won't look like your actual code without unminifying them. To fix this, upload your source maps to Sentry.

First, update `vite.config.ts` to include the `sentryReactRouter` plugin, making sure to pass both the Vite and Sentry configurations to it.


```ts


export default defineConfig((config) => ({
  plugins: [
    hydrogen(),
    oxygen(),
    reactRouter(),
    sentryReactRouter(
      {
        org: "YOUR_ORG",
        project: "YOUR_PROJECT",

        // An auth token is required for uploading source maps;
        // store it in an environment variable to keep it secure.
        authToken: process.env.SENTRY_AUTH_TOKEN,
      },
      config
    ),
    // ... other plugins
  ],
}));
```


Since the `buildEnd` hook will not be executed for Hydrogen, you need to manually upload source maps using the [Sentry CLI](/cli/) instead.


```bash
# Inject debug IDs
sentry-cli sourcemaps inject /path/to/build/dir
# Upload sourcemaps
sentry-cli sourcemaps upload /path/to/build/dir
```


## Verify Your Setup

Let's test your setup and confirm that Sentry is working correctly and sending data to your Sentry project.

### Issues


<!-- Platform-specific content: getting-started-browser-sandbox-warning -->


To verify that Sentry captures errors and creates issues in your Sentry project, throw an error in a loader.

Next, open the `/sentry-test` route in your browser, and you should trigger an error.


```tsx

export async function loader() {
  throw new Error("My first Sentry error!");
}

export default function SentryTestPage() {
  return <div>Loading this page will throw an error</div>;
}
```


### Tracing


To test your tracing configuration, update the previous code snippet by starting a trace to measure the time it takes for the execution of your code.

Open the `/sentry-test` route in your browser. You should start a trace and trigger an error.


```tsx


export async function loader() {
  return Sentry.startSpan(
    {
      op: "test",
      name: "My First Test Trace",
    },
    () => {
      throw new Error("My first Sentry error!");
    }
  );
}

export default function SentryTestPage() {
  return <div>Loading this page will throw an error</div>;
}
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

Now, head over to your project on [Sentry.io](https://sentry.io) to view the collected data (it takes a couple of moments for the data to appear).


**Need help locating the captured errors in your Sentry project?**


## Next Steps

At this point, you should have integrated Sentry into your React Router Framework application and should already be sending data to your Sentry project.

Now's a good time to customize your setup and look into more advanced topics.
Our next recommended steps for you are:

- Explore [practical guides](/guides) on what to monitor, log, track, and investigate after setup
- Learn how to [manually capture errors](/usage)
- Continue to [customize your configuration](/configuration)
- Make use of [React Router-specific features](/platforms/javascript/guides/react-router/features/)
- Get familiar with [Sentry's product features](/product/) like tracing, insights, and alerts


- Find various topics in [Troubleshooting](/troubleshooting)
- [Get support](https://www.sentry.help/en/)
