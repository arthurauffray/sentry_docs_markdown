# Cloudflare


Learn how to manually set up Sentry for Cloudflare Workers and Cloudflare Pages and capture your first errors.


Use this guide for general instructions on using the Sentry SDK with Cloudflare. If you're using any of the listed frameworks, follow their specific setup instructions:

- **[Astro](/platforms/javascript/guides/cloudflare/frameworks/astro/)**
- **[Hono](/platforms/javascript/guides/hono/)** (with @sentry/hono)
- **[Hydrogen](/platforms/javascript/guides/cloudflare/frameworks/hydrogen-react-router/)**
- **[Next.js](/platforms/javascript/guides/cloudflare/frameworks/nextjs/)**
- **[Nuxt](/platforms/javascript/guides/cloudflare/frameworks/nuxt/)**
- **[Remix](/platforms/javascript/guides/cloudflare/frameworks/remix/)**
- **[SvelteKit](/platforms/javascript/guides/cloudflare/frameworks/sveltekit/)**
- **[TanStack Start](/platforms/javascript/guides/cloudflare/frameworks/tanstack-start/)**

> **Cloudflare Workers limitations:** The Cloudflare Workers runtime has some platform-specific limitations that
>   affect tracing. See [Known Limitations](#known-limitations) for details.

<!-- Platform-specific content: getting-started-prerequisites -->


## Install

Choose the features you want to configure, and this guide will show you how:


**Want to learn more about these features?**


### Install the Sentry SDK


Run the command for your preferred package manager to add the Sentry SDK to your application:


<!-- Platform-specific content: getting-started-install -->


## Configure

The main Sentry configuration should happen as early as possible in your app's lifecycle.

### Wrangler Configuration


### Setup for Cloudflare Workers


### Setup for Cloudflare Pages


To use the Sentry SDK, add the `sentryPagesPlugin` as [middleware to your Cloudflare Pages application](https://developers.cloudflare.com/pages/functions/middleware/).

Create a `_middleware.js` file in your [`functions` directory](https://developers.cloudflare.com/pages/functions/) (Cloudflare Pages [middleware](https://developers.cloudflare.com/pages/functions/middleware/)). Create the directory in the root of your project if it doesn't already exist, then create the file and import and initialize the Sentry Cloudflare SDK:


```javascript

export const onRequest = [
  // Make sure Sentry is the first middleware
  Sentry.sentryPagesPlugin((context) => ({
    dsn: "YOUR_DSN_HERE",

    // Adds request headers and IP for users, for more info visit:
    // https://docs.sentry.io/platforms/javascript/guides/cloudflare/configuration/options/#sendDefaultPii
    sendDefaultPii: true,
    // 

    // Enable logs to be sent to Sentry
    enableLogs: true,
    // 
    // 

    // Set tracesSampleRate to 1.0 to capture 100% of spans for tracing.
    // Learn more at
    // https://docs.sentry.io/platforms/javascript/guides/cloudflare/configuration/options/#tracesSampleRate
    tracesSampleRate: 1.0,
    // 
  })),
  // Add more middlewares here
];
```


**Don**


If you don't have access to the `onRequest` middleware API, you can use the `wrapRequestHandler` API instead. For example:


```javascript
// hooks.server.js

export const handle = ({ event, resolve }) => {
  const requestHandlerOptions = {
    options: {
      dsn: event.platform.env.SENTRY_DSN,
      tracesSampleRate: 1.0,
    },
    request: event.request,
    context: event.platform.ctx,
  };
  return Sentry.wrapRequestHandler(requestHandlerOptions, () => resolve(event));
};
```


### Add Readable Stack Traces With Source Maps (Optional)

<!-- Platform-specific content: getting-started-sourcemaps-short-version -->


## Verify Your Setup

Let's test your setup and confirm that Sentry is working correctly and sending data to your Sentry project.

### Issues

First, let's make sure Sentry is correctly capturing errors and creating issues in your project.

#### Cloudflare Workers


Add the following code snippet to your main worker file to create a `/debug-sentry` route that triggers an error when called:


```javascript
export default {
  async fetch(request) {
    const url = new URL(request.url);

    if (url.pathname === "/debug-sentry") {
      throw new Error("My first Sentry error!");
    }

    // Your existing routes and logic here...
    return new Response("...");
  },
};
```


#### Cloudflare Pages


Create a new route that throws an error when called by adding the following code snippet to a file in your `functions` directory, such as `functions/debug-sentry.js`:


```javascript
export async function onRequest(context) {
  throw new Error("My first Sentry error!");
}
```


### Tracing
To test your tracing configuration, update the previous code snippet by starting a trace to measure the time it takes to run your code.

#### Cloudflare Workers

```javascript
export default {
  async fetch(request) {
    const url = new URL(request.url);

    if (url.pathname === "/debug-sentry") {
      await Sentry.startSpan(
        {
          op: "test",
          name: "My First Test Transaction",
        },
        async () => {
          await new Promise((resolve) => setTimeout(resolve, 100)); // Wait for 100ms
          throw new Error("My first Sentry error!");
        }
      );
    }

    // Your existing routes and logic here...
    return new Response("...");
  },
};
```

#### Cloudflare Pages

```javascript
export async function onRequest(context) {
  await Sentry.startSpan(
    {
      op: "test",
      name: "My First Test Transaction",
    },
    async () => {
      await new Promise((resolve) => setTimeout(resolve, 100)); // Wait for 100ms
      throw new Error("My first Sentry error!");
    }
  );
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


## Known Limitations

### Span Durations

Server-side spans will display `0ms` for their durations. In the Cloudflare Workers runtime, `performance.now()` and `Date.now()` only advance after I/O occurs. CPU-bound operations will show zero duration. This is a security measure Cloudflare implements to [mitigate against timing attacks](https://developers.cloudflare.com/workers/runtime-apis/performance/).

This is expected behavior in the Cloudflare Workers environment and affects all frameworks deployed to Cloudflare Workers, including Next.js, Astro, Remix, and others.

### Missing Spans in `waitUntil()`


If you're using Cloudflare's [`waitUntil()`](https://developers.cloudflare.com/workers/runtime-apis/handlers/fetch/#contextwaituntil) to run background tasks, spans created inside `waitUntil()` may not appear in Sentry because the request's root span has already finished before the background work starts.

To capture spans inside `waitUntil()`, wrap your deferred work with `startSpan` and set `forceTransaction: true`. This creates a separate transaction for the background work.

The `forceTransaction: true` option is required because it creates a separate transaction for the `waitUntil()` work. Without it, spans created after the request ends might get lost.


```javascript

export default {
  async fetch(request, env, ctx) {
    // Main request handling
    const response = processRequest(request);

    // Background work with proper tracing
    ctx.waitUntil(
      Sentry.startSpan(
        { name: "background.task", op: "task", forceTransaction: true },
        () => updateCacheAndDatabase()
      )
    );

    return response;
  },
};

async function updateCacheAndDatabase() {
  // Database operations
  // Any spans created here will be captured
}
```


## Next Steps

At this point, you should have integrated Sentry and should already be sending data to your Sentry project.

Now's a good time to customize your setup and look into more advanced topics. Our next recommended steps for you are:

- Explore [practical guides](/guides/) on what to monitor, log, track, and investigate after setup
- Learn how to [manually capture errors](/platforms/javascript/guides/cloudflare/usage/)
- Continue to [customize your configuration](/platforms/javascript/guides/cloudflare/configuration/)
- Make use of [Cloudflare-specific features](/platforms/javascript/guides/cloudflare/features)
- Get familiar with [Sentry's product features](/product) like tracing, insights, and alerts


- Check out setup instructions for popular [frameworks on Cloudflare](/platforms/javascript/guides/cloudflare/frameworks/)
- Find various support topics in [troubleshooting](/troubleshooting)
- [Get support](https://www.sentry.help/en/)
