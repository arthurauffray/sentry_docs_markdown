# Solid


Learn how to manually set up Sentry in your Solid app and capture your first errors.


> **Note:** This SDK guide is specifically for Solid. For instrumenting your SolidStart
>   app, see our [SolidStart guide](/platforms/javascript/guides/solidstart).

<!-- Platform-specific content: getting-started-prerequisites -->


## Step 1: Install

Run the command for your preferred package manager to add the Sentry SDK to your application:

```bash
npm install @sentry/solid --save
```

```bash
yarn add @sentry/solid
```

```bash
pnpm add @sentry/solid
```

## Step 2: Configure

Choose the features you want to configure, and this guide will show you how:


**Want to learn more about these features?**


### Initialize the Sentry SDK

Initialize Sentry as early as possible in your application, for example, in your `index.(jsx|tsx)` file:

```javascript

// 

// 


// this will only initialize your Sentry client in production builds.
if (!DEV) {
  Sentry.init({
    dsn: "YOUR_DSN_HERE",

    // Adds request headers and IP for users, for more info visit:
    // https://docs.sentry.io/platforms/javascript/guides/solid/configuration/options/#sendDefaultPii
    sendDefaultPii: true,

    integrations: [
      // 
      solidRouterBrowserTracingIntegration(),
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
    // We recommend adjusting this value in production
    // Learn more at
    // https://docs.sentry.io/platforms/javascript/configuration/options/#traces-sample-rate
    tracesSampleRate: 1.0,

    // Set `tracePropagationTargets` to control for which URLs trace propagation should be enabled
    tracePropagationTargets: ["localhost", /^https:\/\/yourserver\.io\/api/],
    // 
    // -replay

    // Capture Replay for 10% of all sessions,
    // plus 100% of sessions with an error
    // Learn more at
    // https://docs.sentry.io/platforms/javascript/session-replay/configuration/#general-integration-configuration
    replaysSessionSampleRate: 0.1,
    replaysOnErrorSampleRate: 1.0,
    // -replay
  });
}

const app = document.getElementById("app");

if (!app) throw new Error("No #app element found in the DOM.");

render(() => , app);
```

## Step 3: Capture Solid Errors

To automatically report exceptions from inside a component tree to Sentry, wrap Solid's `ErrorBoundary` with Sentry's helper function:

<!-- Platform-specific content: getting-started-capture-errors -->


## Step 4: Add Readable Stack Traces With Source Maps (Optional)

<!-- Platform-specific content: getting-started-sourcemaps-short-version -->


## Step 5: Avoid Ad Blockers With Tunneling (Optional)

<!-- Platform-specific content: getting-started-tunneling -->


## Step 6: Verify Your Setup

Let's test your setup and confirm that Sentry is working correctly and sending data to your Sentry project.

### Issues

To verify that Sentry captures errors and creates issues in your Sentry project, add the following test button to one of your pages:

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


  Open the page in a browser and click the button to trigger a frontend error.


<!-- Platform-specific content: getting-started-browser-sandbox-warning -->


### Tracing
To test your tracing configuration, update the previous code snippet to start a trace to measure the time it takes for the execution of your code:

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

Open the page in a browser and click the button to trigger a frontend error and trace.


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

Now, head over to your project on [Sentry.io](https://sentry.io/) to view the collected data (it takes a couple of moments for the data to appear).


**Need help locating the captured errors in your Sentry project?**


## Next Steps

At this point, you should have integrated Sentry into your Solid application and should already be sending data to your Sentry project.

Now's a good time to customize your setup and look into more advanced topics. Our next recommended steps for you are:

- Explore [practical guides](/guides/) on what to monitor, log, track, and investigate after setup
- Extend Sentry to your backend using one of our [SDKs](/)
- Continue to [customize your configuration](/configuration)
- Make use of [Solid-specific features](/features)
- Learn how to [manually capture errors](/usage)


- Find various topics in [Troubleshooting](/troubleshooting)
- [Get support](https://sentry.zendesk.com/hc/en-us/)
