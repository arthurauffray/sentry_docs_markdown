# TanStack Start on Cloudflare


Learn how to instrument your TanStack Start app on Cloudflare Workers and capture your first errors with Sentry.


<!-- Platform-specific content: getting-started-primer -->


> **Warning:** This guide is for TanStack Start deployed to **Cloudflare Workers** using the `@cloudflare/vite-plugin`. For Node.js-based deployments, see our [TanStack Start guide](/platforms/javascript/guides/tanstackstart-react/).


## Install

Choose the features you want to configure, and this guide will show you how:


**Want to learn more about these features?**


### Install the Sentry SDK


Run the command for your preferred package manager to add the Sentry SDK to your application:


<!-- Platform-specific content: getting-started-install -->


## Configure

When deploying TanStack Start to Cloudflare Workers, you need to wrap the server entry point with `Sentry.withSentry` from `@sentry/cloudflare`. TanStack Start allows you to create a custom server entry file for this purpose.

### Wrangler Configuration


### Create a Custom Server Entry


Create a `src/server.ts` file that wraps the TanStack Start handler with Sentry.

Use `wrapFetchWithSentry` from `@sentry/tanstackstart-react` to instrument TanStack Start server functions with tracing.

> **Note:** Due to type differences between TanStack Start and Cloudflare Workers, you'll need to add a `// @ts-expect-error` comment as shown in the example. This is expected and doesn't affect functionality.


```typescript


export default Sentry.withSentry(
  () => ({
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
    tracesSampleRate: 1.0,
    // 
  }),
  // @ts-expect-error - handler is not typed as a Cloudflare handler
  wrapFetchWithSentry(handler)
);
```


### Update Wrangler Configuration


Update your `wrangler.jsonc` (or `wrangler.toml`) to use your custom server entry:


```json {filename:wrangler.jsonc}
 {
   "name": "my-tanstack-app",
+     "main": "src/server.ts",
   // ... rest of config
 }
```


### Configure Client-Side Sentry


Initialize Sentry in your `src/router.tsx` file for client-side error tracking:


```tsx {filename:src/router.tsx}
+import * as Sentry from "@sentry/tanstackstart-react";
 import { createRouter } from '@tanstack/react-router'

export const getRouter = () => {
  const router = createRouter();

+ if (!router.isServer) {
+   Sentry.init({
+     dsn: "YOUR_DSN_HERE",
+
+     // Adds request headers and IP for users, for more info visit:
+     // https://docs.sentry.io/platforms/javascript/guides/tanstackstart-react/configuration/options/#sendDefaultPii
+     sendDefaultPii: true,
+
+     integrations: [
+       // 
+       Sentry.tanstackRouterBrowserTracingIntegration(router),
+       // 
+       // -replay
+       Sentry.replayIntegration(),
+       // -replay
+       // -feedback
+       Sentry.feedbackIntegration({
+         // Additional SDK configuration goes in here, for example:
+         colorScheme: "system",
+       }),
+       // -feedback
+     ],
+     // 
+
+     // Enable logs to be sent to Sentry
+     enableLogs: true,
+     // 
+     // 
+
+     // Set tracesSampleRate to 1.0 to capture 100% of spans for tracing.
+     tracesSampleRate: 1.0,
+     // 
+     // -replay
+
+     // Capture Replay for 10% of all sessions,
+     // plus for 100% of sessions with an error.
+     replaysSessionSampleRate: 0.1,
+     replaysOnErrorSampleRate: 1.0,
+     // -replay
+   });
+ }

  return router;
}
```


### Capture Server-Side Errors


To capture server-side errors from HTTP requests and server function calls, add Sentry's global middlewares to `createStart()` in your `src/start.ts` file.

The Sentry middleware should be the first middleware in the arrays to ensure all errors are captured.

> **Note:** SSR rendering exceptions are not captured by the middleware. Use
>   `captureException` to manually capture those errors.


```tsx

export const startInstance = createStart(() => {
  return {
    requestMiddleware: [sentryGlobalRequestMiddleware],
    functionMiddleware: [sentryGlobalFunctionMiddleware],
  };
});
```


### Add Readable Stack Traces With Source Maps (Optional)


## Verify Your Setup


To verify Sentry is capturing errors, add a test button to one of your pages:


```tsx
<button
  type="button"
  onClick={() => {
    throw new Error("Sentry Test Error");
  }}
>
  Break the world
</button>
```


Run your app with `wrangler dev` (or through your Vite build with Cloudflare plugin), click the button, and check your Sentry project for the error.


**Need help locating the captured errors in your Sentry project?**


## Next Steps

At this point, you should have integrated Sentry and should already be sending data to your Sentry project.

Now's a good time to customize your setup and look into more advanced topics. Our next recommended steps for you are:

- Learn how to [manually capture errors](/platforms/javascript/guides/cloudflare/usage/)
- Continue to [customize your configuration](/platforms/javascript/guides/cloudflare/configuration/)
- Make use of [Cloudflare-specific features](/platforms/javascript/guides/cloudflare/features)
- Get familiar with [Sentry's product features](/product) like tracing, insights, and alerts


- Check out setup instructions for other popular [frameworks on Cloudflare](/platforms/javascript/guides/cloudflare/frameworks/)
- Find various support topics in [troubleshooting](/troubleshooting)
- [Get support](https://www.sentry.help/en/)
