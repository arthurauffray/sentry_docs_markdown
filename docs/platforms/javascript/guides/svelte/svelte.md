# Svelte


Learn how to manually set up Sentry in your Svelte app and capture your first errors.


<!-- Platform-specific content: getting-started-prerequisites -->


## Install

### Install the Sentry SDK


Run the command for your preferred package manager to add the Sentry SDK to your application:


```bash
npm install @sentry/svelte --save
```

```bash
yarn add @sentry/svelte
```

```bash
pnpm add @sentry/svelte
```


## Configure

Choose the features you want to configure, and this guide will show you how:


**Want to learn more about these features?**


To use the SDK, initialize it in your Svelte entry point before bootstrapping your app. In a typical Svelte project, that is your `main.js` or `main.ts` file.


```javascript {filename: main.js}


// Initialize the Sentry SDK here
Sentry.init({
  dsn: "YOUR_DSN_HERE",

  // Adds request headers and IP for users, for more info visit:
  // https://docs.sentry.io/platforms/javascript/guides/svelte/configuration/options/#sendDefaultPii
  sendDefaultPii: true,

  integrations: [
    // 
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

const app = mount(App, {
  target: document.getElementById("app"),
});

export default app;
```

```javascript {filename: main.js}


// Initialize the Sentry SDK here
Sentry.init({
  dsn: "YOUR_DSN_HERE",
  integrations: [
    // 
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

const app = new App({
  target: document.getElementById("app"),
});

export default app;
```


### Add Readable Stack Traces With Source Maps (Optional)

<!-- Platform-specific content: getting-started-sourcemaps-short-version -->


### Avoid Ad Blockers With Tunneling (Optional)

<!-- Platform-specific content: getting-started-tunneling -->


## Verify Your Setup

Let's test your setup and confirm that Sentry is working correctly and sending data to your Sentry project.

### Issues


To verify that Sentry captures errors and creates issues in your Sentry project, add the following test button to one of your pages, which will trigger an error that Sentry will capture when you click it.


  Open the page in a browser and click the button to trigger a frontend error.


<!-- Platform-specific content: getting-started-browser-sandbox-warning -->


```jsx {filename:SomeComponent.svelte}
<button
  type="button"
  onclick={() => {
    throw new Error("Sentry Frontend Error");
  }}
>
  Throw error
</button>
```

```jsx {filename:SomeComponent.svelte}
<button
  type="button"
  on:click={() => {
    throw new Error("Sentry Frontend Error");
  }}
>
  Throw error
</button>
```


### Tracing


To test your tracing configuration, update the previous code snippet to start a performance trace to measure the time it takes for the execution of your code.

Then, open the page in a browser and click the button to trigger a frontend error and performance trace.


```jsx {filename:SomeComponent.svelte}
<button
  type="button"
  onClick={() => {
    Sentry.startSpan({ op: "test", name: "Example Frontend Span" }, () => {
      setTimeout(() => {
        throw new Error("Sentry Frontend Error");
      }, 99);
    });
  }}
>
  Throw error
</button>
```

```jsx {filename:SomeComponent.svelte}
<button
  type="button"
  on:click={() => {
    Sentry.startSpan({ op: "test", name: "Example Frontend Span" }, () => {
      setTimeout(() => {
        throw new Error("Sentry Frontend Error");
      }, 99);
    });
  }}
>
  Throw error
</button>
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

Now, head over to your project on [Sentry.io](https://sentry.io/) to view the collected data (it takes a couple of moments for the data to appear).


**Need help locating the captured errors in your Sentry project?**


## Next Steps

At this point, you should have integrated Sentry into your Svelte application and should already be sending data to your Sentry project.

Now's a good time to customize your setup and look into more advanced topics. Our next recommended steps for you are:

- Explore [practical guides](/guides/) on what to monitor, log, track, and investigate after setup
- Extend Sentry to your backend using one of our [SDKs](/)
- Continue to [customize your configuration](/configuration)
- Make use of [Svelte-specific features](/features)
- Learn how to [manually capture errors](/usage)


- Find various topics in [Troubleshooting](/troubleshooting)
- [Get support](https://www.sentry.help/en/)
