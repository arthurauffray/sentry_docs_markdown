# React


Learn how to set up Sentry in your React application, capture your first errors and traces, and view them in Sentry.


<!-- Platform-specific content: llm-rules-platform -->


<!-- Platform-specific content: getting-started-prerequisites -->


> **Using React Server Components or a React framework?:** If you're using Next.js, Remix, or another framework with server-side rendering, use the dedicated SDK instead:
>
> - [Next.js](/platforms/javascript/guides/nextjs/)
> - [Remix](/platforms/javascript/guides/remix/)
> - [Gatsby](/platforms/javascript/guides/gatsby/)
>
> This guide is for client-side React applications (SPAs) built with tools like Vite or custom bundler configurations.


## Install

Install the Sentry SDK using your preferred package manager:

```bash
npm install @sentry/react --save
```

```bash
yarn add @sentry/react
```

```bash
pnpm add @sentry/react
```

## Configure

Choose the features you want to configure:


**Want to learn more about these features?**


### Initialize the Sentry SDK

Create a file in your project's root directory (e.g., `instrument.js`) and add your Sentry configuration.

This file must be imported **before** any other imports in your application entry point.


```javascript

Sentry.init({
  dsn: "YOUR_DSN_HERE",

  // Adds request headers and IP for users, for more info visit:
  // https://docs.sentry.io/platforms/javascript/guides/react/configuration/options/#sendDefaultPii
  sendDefaultPii: true,

  integrations: [
    // 
    // If you're using react router, use the integration for your react router version instead.
    // Learn more at
    // https://docs.sentry.io/platforms/javascript/guides/react/configuration/integrations/react-router/
    Sentry.browserTracingIntegration(),
    // 
    // -replay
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
  // Learn more at
  // https://docs.sentry.io/platforms/javascript/configuration/options/#traces-sample-rate
  tracesSampleRate: 1.0,

  // Set `tracePropagationTargets` to control for which URLs trace propagation should be enabled
  tracePropagationTargets: [/^\//, /^https:\/\/yourserver\.io\/api/],
  // 
  // -replay

  // Capture Replay for 10% of all sessions,
  // plus for 100% of sessions with an error
  // Learn more at
  // https://docs.sentry.io/platforms/javascript/session-replay/configuration/#general-integration-configuration
  replaysSessionSampleRate: 0.1,
  replaysOnErrorSampleRate: 1.0,
  // -replay
});
```


### Apply Instrumentation to Your App

Import your Sentry configuration as the **first import** in your application entry point, then render your app.


```javascript
// Sentry initialization should be imported first!


const container = document.getElementById("app");
const root = createRoot(container);
root.render();
```


### Capture React Errors (React 19+)

React 19 introduced error hooks that integrate directly with Sentry. Configure `createRoot` or `hydrateRoot` with error handlers using `reactErrorHandler` for comprehensive error capture.


```javascript


const container = document.getElementById("app");
const root = createRoot(container, {
  // Callback called when an error is thrown and not caught by an ErrorBoundary.
  onUncaughtError: Sentry.reactErrorHandler((error, errorInfo) => {
    console.warn("Uncaught error", error, errorInfo.componentStack);
  }),
  // Callback called when React catches an error in an ErrorBoundary.
  onCaughtError: Sentry.reactErrorHandler(),
  // Callback called when React automatically recovers from errors.
  onRecoverableError: Sentry.reactErrorHandler(),
});
root.render();
```


Use the `ErrorBoundary` component to capture rendering errors and display a fallback UI.

```javascript


function App() {
  return (
    <Sentry.ErrorBoundary fallback={<p>An error has occurred</p>}>
      
    </Sentry.ErrorBoundary>
  );
}
```

Learn more about [ErrorBoundary options](/platforms/javascript/guides/react/features/error-boundary/).


### Add Readable Stack Traces With Source Maps

Source maps are **essential for debugging production errors**. Without them, stack traces point to minified code.

Run the Sentry wizard to configure source map uploads for your bundler:

- **[Vite](/platforms/javascript/guides/react/sourcemaps/uploading/vite/)** — Recommended for new projects
- **[Webpack](/platforms/javascript/guides/react/sourcemaps/uploading/webpack/)** — Common in existing projects
- **[Rollup](/platforms/javascript/guides/react/sourcemaps/uploading/rollup/)** or **[esbuild](/platforms/javascript/guides/react/sourcemaps/uploading/esbuild/)** — For custom setups


```bash
npx @sentry/wizard@latest -i sourcemaps
```


### Set Up Routing (Optional)

If you're using client-side routing, configure Sentry to capture navigation events for better performance insights.

Select your router:

- [React Router v7](/platforms/javascript/guides/react/features/react-router/v7/)
- [React Router v6](/platforms/javascript/guides/react/features/react-router/v6/)
- [Older versions](/platforms/javascript/guides/react/features/react-router/)
- [TanStack Router](/platforms/javascript/guides/react/features/tanstack-router/)


```javascript


Sentry.init({
  dsn: "YOUR_DSN_HERE",
  integrations: [
    Sentry.reactRouterV7BrowserTracingIntegration({
      useEffect: React.useEffect,
      useLocation,
      useNavigationType,
      createRoutesFromChildren,
      matchRoutes,
    }),
  ],
});
```


### Capture Redux State Data (Optional)

Capture Redux state and actions with your errors using `Sentry.createReduxEnhancer`.

Learn more about [Redux integration options](/platforms/javascript/guides/react/features/redux/).


```javascript


const sentryEnhancer = Sentry.createReduxEnhancer();

const store = createStore(rootReducer, compose(sentryEnhancer));
```


### Avoid Ad Blockers With Tunneling (Optional)

Some ad blockers prevent Sentry events from being sent. Use the `tunnel` option to route events through your server.

Learn more about [setting up tunneling](/platforms/javascript/guides/react/troubleshooting/#using-the-tunnel-option).


```javascript
Sentry.init({
  dsn: "YOUR_DSN_HERE",
  tunnel: "/tunnel",
});
```


## Verify Your Setup

<!-- Platform-specific content: getting-started-browser-sandbox-warning -->


Add a test button to trigger an error, then check Sentry to confirm it's working.

**Errors** — [Open Issues](https://sentry.io/orgredirect/organizations/:orgslug/issues/)

You should see "Sentry Test Error" with a stack trace pointing to your source code (if source maps are configured).


**Tracing** — [Open Traces](https://sentry.io/orgredirect/organizations/:orgslug/explore/traces/)

You should see page load traces and the test span. Learn more about [custom instrumentation](/platforms/javascript/guides/react/tracing/instrumentation/custom-instrumentation/).


**Session Replay** — [Open Replays](https://sentry.io/orgredirect/organizations/:orgslug/replays/)

Watch a video-like recording of your session, including the moment the error occurred. Learn more about [Session Replay configuration](/platforms/javascript/guides/react/session-replay/).


**Logs** — [Open Logs](https://sentry.io/orgredirect/organizations/:orgslug/explore/logs/) 

See structured log entries from your application. Learn more about [Logs configuration](/platforms/javascript/guides/react/logs/).


```javascript
<button
  type="button"
  onClick={() => {
    throw new Error("Sentry Test Error");
  }}
>
  Break the world
</button>
```


To test tracing, wrap the error in a span:

```javascript
<button
  type="button"
  onClick={() => {
    Sentry.startSpan({ op: "test", name: "Example Frontend Span" }, () => {
      setTimeout(() => {
        throw new Error("Sentry Test Error");
      }, 99);
    });
  }}
>
  Break the world
</button>
```


Send logs from anywhere in your app:

```javascript
Sentry.logger.info("User action", { userId: "123" });
Sentry.logger.warn("Slow response", { duration: 5000 });
Sentry.logger.error("Operation failed", { reason: "timeout" });
```


**Not seeing events in Sentry?**

**1. Enable debug mode** to see SDK activity in the console:

```javascript
Sentry.init({
  dsn: "YOUR_DSN_HERE",
  debug: true,
});
```

**2. Check your DSN** — Ensure it's correctly copied from your [Sentry project settings](https://sentry.io/orgredirect/organizations/:orgslug/projects/).

**3. Disable ad blockers** — Some ad blockers prevent Sentry from sending events. See [tunneling](#avoid-ad-blockers-with-tunneling-optional) for a workaround.

**4. Check your quota** — View your [usage stats](https://sentry.io/orgredirect/organizations/:orgslug/stats/) to ensure you haven't exceeded your plan limits.

For more help, see the [Troubleshooting page](/troubleshooting/).


## Next Steps

You've successfully integrated Sentry into your React application! Here's what to explore next:

- Explore [practical guides](/guides/) on what to monitor, log, track, and investigate after setup
- [Session Replay](/platforms/javascript/guides/react/session-replay/) — Watch video-like reproductions of user sessions to debug errors in context
- [Distributed Tracing](/platforms/javascript/guides/react/tracing/distributed-tracing/) — Trace requests from your React frontend to backend services
- [Connect GitHub + Seer](/organization/integrations/source-code-mgmt/github/#installing-github) — Enable AI-powered [root cause analysis](/product/ai-in-sentry/seer/) by connecting your repository
- [Logs](/platforms/javascript/guides/react/logs/) — Send structured logs correlated with errors and traces
- [Metrics](/platforms/javascript/guides/react/metrics/)  — Track custom counters, gauges, and distributions to monitor application health
