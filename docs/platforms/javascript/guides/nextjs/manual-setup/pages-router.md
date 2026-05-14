# Pages Router Setup


Manual setup for Next.js applications using the Pages Router.


> **Note:** For the fastest setup, we recommend using the [wizard
>   installer](/platforms/javascript/guides/nextjs).

This guide covers manual setup for **Next.js applications using the Pages Router**. For other setups, see:

- [App Router Setup](/platforms/javascript/guides/nextjs/manual-setup/) - For applications using the App Router (Next.js 15+)
- [Webpack Setup](/platforms/javascript/guides/nextjs/manual-setup/webpack-setup/) - For applications not using Turbopack

<!-- Platform-specific content: getting-started-prerequisites -->


Choose the features you want to configure:


## Install


### Install the Sentry SDK

Run the command for your preferred package manager to add the Sentry SDK to your application.


```bash
npm install @sentry/nextjs --save
```

```bash
yarn add @sentry/nextjs
```

```bash
pnpm add @sentry/nextjs
```


## Configure


### Apply Instrumentation to Your App

Extend your app's default Next.js options by adding `withSentryConfig` into your `next.config.ts` (or `next.config.js`) file.

> **Note:** Pages Router applications typically use Webpack. The Webpack configuration
>   includes auto-instrumentation options that automatically wrap your API routes
>   and page data fetching methods.


```typescript {filename:next.config.ts}


const nextConfig: NextConfig = {
  // Your existing Next.js configuration
};

export default withSentryConfig(nextConfig, {
  org: "YOUR_ORG",
  project: "YOUR_PROJECT",

  // Only print logs for uploading source maps in CI
  silent: !process.env.CI,

  // Webpack-specific options for Pages Router
  webpack: {
    // Auto-instrument API routes and data fetching methods (default: true)
    autoInstrumentServerFunctions: true,

    // Auto-instrument middleware (default: true)
    autoInstrumentMiddleware: true,

    // Tree-shake Sentry logger statements to reduce bundle size
    treeshake: {
      removeDebugLogging: true,
    },
  },
});
```

```typescript {filename:next.config.ts}


const nextConfig: NextConfig = {
  // Your existing Next.js configuration
};

export default withSentryConfig(nextConfig, {
  org: "YOUR_ORG",
  project: "YOUR_PROJECT",

  // Only print logs for uploading source maps in CI
  silent: !process.env.CI,
});
```


### Initialize Sentry SDKs

Create the following files in your application's root directory (or `src` folder if you have one):

- `sentry.client.config.ts` - Client-side SDK initialization
- `sentry.server.config.ts` - Server-side SDK initialization
- `sentry.edge.config.ts` - Edge runtime SDK initialization (if using edge routes)

> **Tip:** Include your DSN directly in these files, or use a _public_ environment
>   variable like `NEXT_PUBLIC_SENTRY_DSN`.


```typescript {filename:sentry.client.config.ts}

Sentry.init({
  dsn: "YOUR_DSN_HERE",

  // Adds request headers and IP for users
  sendDefaultPii: true,
  // 

  // Capture 100% in dev, 10% in production
  // Adjust based on your traffic volume
  tracesSampleRate: process.env.NODE_ENV === "development" ? 1.0 : 0.1,
  // 
  integrations: [
    // -replay
    Sentry.replayIntegration(),
    // -replay
  ],
  // -replay

  // Capture Replay for 10% of all sessions,
  // plus for 100% of sessions with an error
  replaysSessionSampleRate: 0.1,
  replaysOnErrorSampleRate: 1.0,
  // -replay
  // 

  // Enable logs to be sent to Sentry
  enableLogs: true,
  // 
});
```

```typescript {filename:sentry.server.config.ts}

Sentry.init({
  dsn: "YOUR_DSN_HERE",

  // Adds request headers and IP for users
  sendDefaultPii: true,
  // 

  // Capture 100% in dev, 10% in production
  // Adjust based on your traffic volume
  tracesSampleRate: process.env.NODE_ENV === "development" ? 1.0 : 0.1,
  // 
  // 

  // Enable logs to be sent to Sentry
  enableLogs: true,
  // 
});
```

```typescript {filename:sentry.edge.config.ts}

Sentry.init({
  dsn: "YOUR_DSN_HERE",

  // Adds request headers and IP for users
  sendDefaultPii: true,
  // 

  // Capture 100% in dev, 10% in production
  // Adjust based on your traffic volume
  tracesSampleRate: process.env.NODE_ENV === "development" ? 1.0 : 0.1,
  // 
  // 

  // Enable logs to be sent to Sentry
  enableLogs: true,
  // 
});
```

> **Adjust sample rates for production:** Monitor your [usage stats](https://sentry.io/orgredirect/organizations/:orgslug/settings/stats/?dataCategory=spans) and adjust `tracesSampleRate` based on your traffic volume. Learn more about [sampling configuration](/platforms/javascript/guides/nextjs/configuration/sampling/).


### Capture Pages Router Errors

Create or update `pages/_error.tsx` to capture errors that occur during server-side rendering or in page components.

The `getInitialProps` method captures the error asynchronously, ensuring Sentry has time to send the error before serverless functions terminate.


<!-- Platform-specific content: getting-started-capture-errors/nextjs/pages-router-error -->


### Source Maps (Optional)

Add the `authToken` option to your `next.config.ts` to enable readable stack traces. Set the `SENTRY_AUTH_TOKEN` environment variable in your CI/CD.

> **Important:** Keep your auth token secret and out of version control.


```typescript
export default withSentryConfig(nextConfig, {
  org: "YOUR_ORG",
  project: "YOUR_PROJECT",

  // Pass the auth token
  authToken: process.env.SENTRY_AUTH_TOKEN,

  // Upload a larger set of source maps for prettier stack traces
  widenClientFileUpload: true,
});
```

```sh
SENTRY_AUTH_TOKEN=___ORG_AUTH_TOKEN___
```


## Error Monitoring

Test your error monitoring setup by throwing an error and viewing it in Sentry.


### Throw a Test Error

Add this button to any page and click it to trigger a test error.


```tsx
export default function Home() {
  return (
    <button
      type="button"
      onClick={() => {
        throw new Error("Sentry Test Error");
      }}
    >
      Throw Test Error
    </button>
  );
}
```


### Verify

Open [**Issues**](https://sentry.io/orgredirect/organizations/:orgslug/issues/) in Sentry to see your test error. [Learn more about capturing errors](/platforms/javascript/guides/nextjs/usage/).

## Verify Additional Features

Based on the features you selected above, verify each one is working correctly.


### Session Replay

Session Replay captures video-like reproductions of user sessions. It's configured with `replayIntegration()` in your client config.

**Verify:** Trigger an error or navigate your app, then check [**Replays**](https://sentry.io/orgredirect/organizations/:orgslug/replays/) in Sentry.


```typescript
Sentry.init({
  dsn: "YOUR_DSN_HERE",

  integrations: [Sentry.replayIntegration()],

  replaysSessionSampleRate: 0.1,
  replaysOnErrorSampleRate: 1.0,
});
```


### Tracing

Tracing is configured with `tracesSampleRate` in your SDK init files. Next.js routes and API calls are automatically instrumented.

**Verify:** Navigate to any page, then check [**Traces**](https://sentry.io/orgredirect/organizations/:orgslug/explore/traces/) in Sentry.


```typescript
Sentry.init({
  dsn: "YOUR_DSN_HERE",

  tracesSampleRate: process.env.NODE_ENV === "development" ? 1.0 : 0.1,
});
```


### Logs 

Logs are enabled with `enableLogs: true` in your SDK config. Use the Sentry logger to send structured logs.

**Verify:** Add a log statement, trigger it, then check [**Logs**](https://sentry.io/orgredirect/organizations/:orgslug/explore/logs/) in Sentry.


```typescript

Sentry.logger.info("User action", { userId: "123" });
Sentry.logger.warn("Warning message");
Sentry.logger.error("Error occurred");
```


## Vercel Cron Jobs (Optional)

Automatically create [Cron Monitors](/product/monitors-and-alerts/monitors/crons/) in Sentry for your [Vercel cron jobs](https://vercel.com/docs/cron-jobs).


### Enable Automatic Cron Monitoring

Add the `automaticVercelMonitors` option to your `next.config.ts`.


```typescript

export default withSentryConfig(nextConfig, {
  automaticVercelMonitors: true,
});
```


<h2 data-no-number>Hybrid Apps (App Router + Pages Router)</h2>

If your application uses both the App Router and Pages Router:

1. Follow the [App Router Setup](/platforms/javascript/guides/nextjs/manual-setup/) for App Router components
2. Add the `pages/_error.tsx` file from this guide for Pages Router error handling
3. Both routers share the same Sentry configuration files

> **Note:** The Sentry SDK automatically detects which router is being used and applies
>   the appropriate instrumentation.

<h2 data-no-number>Next Steps</h2>

- [Logs Integrations](/platforms/javascript/guides/nextjs/logs/#integrations) - Connect popular logging libraries like Pino, Winston, and Bunyan
- [Distributed Tracing](/platforms/javascript/guides/nextjs/tracing/distributed-tracing/) - Trace requests across services and microservices
- [AI Agent Monitoring](/platforms/javascript/guides/nextjs/ai-agent-monitoring/) - Monitor AI agents built with Vercel AI SDK, LangChain, and more
- [Connect GitHub + Seer](/integrations/source-code-mgmt/github/#installing-github) - Enable AI-powered [root cause analysis](/product/ai-in-sentry/seer/)
- [Configuration Options](/platforms/javascript/guides/nextjs/configuration/) - Explore extended SDK configuration


- Try the [installation wizard](/platforms/javascript/guides/nextjs/) for automatic setup
- [Get support](https://www.sentry.help/en/)
