# Gatsby


Learn how to set up Sentry in your Gatsby application, capture your first errors and traces, and view them in Sentry.


<!-- Platform-specific content: getting-started-prerequisites -->


## Step 1: Install

### Install the Sentry SDK

Run the command for your preferred package manager to add the Sentry SDK to your application:

```bash
npm install @sentry/gatsby --save
```

```bash
yarn add @sentry/gatsby
```

```bash
pnpm add @sentry/gatsby
```

> **Note:** `@sentry/gatsby` is a wrapper around the `@sentry/react` package, with additional Gatsby-specific functionality. This means that you can import all methods available in the `@sentry/react` package from `@sentry/gatsby`.

### Register the Sentry SDK

Register `@sentry/gatsby` in your Gatsby configuration file (typically `gatsby-config.(js|ts)`).

```javascript{filename:gatsby-config.(js|ts)}
module.exports = {
  plugins: [
    {
      resolve: "@sentry/gatsby",
    },
  ],
};
```

```javascript{filename:gatsby-config.(js|ts)}

const config: GatsbyConfig = {
  plugins: [
    // ...
    {
      resolve: "@sentry/gatsby"
    },
  ],
};

export default config;
```

## Step 2: Configure

Choose the features you want to configure, and this guide will show you how:


**Want to learn more about these features?**


### Initialize the Sentry SDK

Initialize Sentry as early as possible in your application. For this, create a new file `sentry.config.(js|ts)` in your project root and add the following:

```javascript

Sentry.init({
  dsn: "YOUR_DSN_HERE",

  // Adds request headers and IP for users, for more info visit:
  // https://docs.sentry.io/platforms/javascript/guides/gatsby/configuration/options/#sendDefaultPii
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

## Step 3: Add Readable Stack Traces With Source Maps (Optional)

<!-- Platform-specific content: getting-started-sourcemaps-short-version -->


## Step 4: Avoid Ad Blockers With Tunneling (Optional)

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
To test your tracing configuration, update the previous code snippet and wrap the error in a custom span:

```javascript
<button
  type="button"
  onClick={() => {
    Sentry.startSpan({ op: "test", name: "Example Frontend Span" }, () => {
      throw new Error("Sentry Test Error");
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

At this point, you should have integrated Sentry into your Gatsby application and should already be sending data to your Sentry project.

Now's a good time to customize your setup and look into more advanced topics. Our next recommended steps for you are:

- Explore [practical guides](/guides/) on what to monitor, log, track, and investigate after setup
- Extend Sentry to your backend using one of our [SDKs](/)
- Continue to [customize your configuration](/configuration)
- Learn how to [manually capture errors](/usage)


- Find various topics in [Troubleshooting](/troubleshooting)
- [Get support](https://sentry.zendesk.com/hc/en-us/)
