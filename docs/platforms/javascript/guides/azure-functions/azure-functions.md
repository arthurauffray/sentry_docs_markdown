# Azure Functions


Learn how to manually set up Sentry in your Azure Functions and capture your first errors.


<!-- Platform-specific content: getting-started-prerequisites -->


## Step 1: Install

Choose the features you want to configure, and this guide will show you how:


**Want to learn more about these features?**


### Install the Sentry SDK

Run the command for your preferred package manager to add `@sentry/node` as a runtime dependency to your application:

<!-- Platform-specific content: getting-started-install -->


## Step 2: Configure

Make sure to initialize Sentry at the top of your function file before importing any other modules:

```javascript
const Sentry = require("@sentry/node");
// 
const { nodeProfilingIntegration } = require("@sentry/profiling-node");

// 
Sentry.init({
  dsn: "YOUR_DSN_HERE",

  // Adds request headers and IP for users, for more info visit:
  // https://docs.sentry.io/platforms/javascript/guides/azure-functions/configuration/options/#sendDefaultPii
  sendDefaultPii: true,
  // 

  integrations: [nodeProfilingIntegration()],
  // 
  // 

  // Add Performance Monitoring by setting tracesSampleRate
  // Set tracesSampleRate to 1.0 to capture 100% of transactions
  // We recommend adjusting this value in production
  // Learn more at
  // https://docs.sentry.io/platforms/javascript/configuration/options/#traces-sample-rate
  tracesSampleRate: 1.0,
  // 
  // 

  // Enable profiling for a percentage of sessions
  // Learn more at
  // https://docs.sentry.io/platforms/javascript/configuration/options/#profileSessionSampleRate
  profileSessionSampleRate: 1.0,
  // 
  // 

  // Enable logs to be sent to Sentry
  enableLogs: true,
  // 
});

// your function code
```

### Capture Errors

Because Azure Functions are short-lived, you have to explicitly `flush` Sentry events after calling `captureException`, or they may be lost before being sent to Sentry.

```javascript
const Sentry = require("@sentry/node");

// your Sentry init code

module.exports = async function (context, req) {
  try {
    // Your function code
  } catch (e) {
    // use Sentry.withScope to enrich the event with request data
    Sentry.withScope((scope) => {
      // Attach request context (requires sendDefaultPii: true)
      scope.setSDKProcessingMetadata({ request: req });
      Sentry.captureException(e);
    });
    await Sentry.flush(2000);
  }
  // ...
};
```

## Step 3: Add Readable Stack Traces With Source Maps (Optional)

<!-- Platform-specific content: getting-started-sourcemaps-short-version -->


## Step 4: Verify Your Setup

Let's test your setup and confirm that Sentry is working correctly and sending data to your Sentry project.

### Issues

First, let's verify that Sentry captures errors and creates issues in your Sentry project. Add an intentional error in your function:

```javascript
const Sentry = require("@sentry/node");

module.exports = async function (context, req) {
  try {
    // This function does not exist, triggering an error
    await notExistFunction();
  } catch (e) {
    Sentry.withScope((scope) => {
      scope.setSDKProcessingMetadata({ request: req });
      Sentry.captureException(e);
    });
  }

  // Wait for the event to be sent before the function execution ends
  await Sentry.flush(2000);

  context.res = {
    status: 500,
    body: "Test error sent to Sentry.",
  };
};
```

Deploy and trigger your function to throw an error.


### Tracing
To test tracing, update your function to include a custom span:

```javascript
const Sentry = require("@sentry/node");

module.exports = async function (context, req) {
  await Sentry.startSpan({ name: "My Custom Span", op: "task" }, async () => {
    // Simulate some work
    await new Promise((resolve) => setTimeout(resolve, 100));
  });

  // Wait for the event to be sent before the function execution ends
  await Sentry.flush(2000);

  context.res = {
    status: 200,
    body: "Hello world!",
  };
};
```

Deploy and trigger your function to start a child span.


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

At this point, you should have integrated Sentry into your Azure Function and should already be sending data to your Sentry project.

Now's a good time to customize your setup and look into more advanced topics. Our next recommended steps for you are:

- Explore [practical guides](/guides/) on what to monitor, log, track, and investigate after setup
- Continue to [customize your configuration](/configuration)
- Learn how to [manually capture errors](/usage)
- Get familiar with [Sentry's product features](/) like tracing, insights, and alerts


- Find various topics in [Troubleshooting](/troubleshooting)
- [Get support](https://sentry.zendesk.com/hc/en-us/)
