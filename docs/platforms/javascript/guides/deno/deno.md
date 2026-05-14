# Deno


Learn how to manually set up Sentry in your Deno app and capture your first errors.


> **Note:** This SDK is currently in **beta**. Beta features are still in progress and may have bugs. Please reach out on [GitHub](https://github.com/getsentry/sentry-javascript/issues/new/choose) if you have any feedback or concerns

<!-- Platform-specific content: getting-started-prerequisites -->


## Install

Choose the features you want to configure, and this guide will show you how:


**Want to learn more about these features?**


### Import the Sentry SDK


Import the Sentry Deno SDK directly from the npm registry, before importing any other modules:


```javascript

// your other imports
```


## Configure

### Initialize the Sentry SDK


Initialize Sentry as early as possible in your app:


```javascript

// your other imports

Sentry.init({
  dsn: "YOUR_DSN_HERE",

  // Adds request headers and IP for users, for more info visit:
  // https://docs.sentry.io/platforms/javascript/guides/deno/configuration/options/#sendDefaultPii
  sendDefaultPii: true,
  // 

  // Set tracesSampleRate to 1.0 to capture 100%
  // of transactions for performance monitoring.
  // We recommend adjusting this value in production
  // Learn more at
  // https://docs.sentry.io/platforms/javascript/configuration/options/#traces-sample-rate
  tracesSampleRate: 1.0,
  // 
  // 

  // Enable logs to be sent to Sentry
  enableLogs: true,
  // 
});
```


### Enable Network Access


To make sure the SDK can send events, enable network access for your Sentry ingestion domain:


```bash
deno run --allow-net=___ORG_INGEST_DOMAIN___ index.ts
```


### Allow Access to Source Files


Grant read access to your source files so that the SDK can include your source code in stack traces:


```bash
deno run --allow-read=./src index.ts
```


### Add Readable Stack Traces With Source Maps (Optional)

<!-- Platform-specific content: getting-started-sourcemaps-short-version -->


## Verify Your Setup

Let's test your setup and confirm that Sentry is working correctly and sending data to your Sentry project.

### Issues


First, let's verify that Sentry captures errors and creates issues in your Sentry project. Add the following code snippet to your main application file, which will call an undefined function, triggering an error that Sentry will capture:


```javascript
setTimeout(() => {
  try {
    foo();
  } catch (e) {
    Sentry.captureException(e);
  }
}, 99);
```


### Tracing


To test your tracing configuration, update the previous code snippet by starting a trace to measure the time it takes for the execution of your code:


```javascript
Sentry.startSpan(
  {
    op: "test",
    name: "My First Test Transaction",
  },
  () => {
    setTimeout(() => {
      try {
        foo();
      } catch (e) {
        Sentry.captureException(e);
      }
    }, 99);
  }
);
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

Finally, head over to your project on [Sentry.io](https://sentry.io/) to view the collected data (it takes a couple of moments for the data to appear).


**Need help locating the captured errors in your Sentry project?**


## Next Steps

At this point, you should have integrated Sentry into your Deno application and should already be sending data to your Sentry project.

Now's a good time to customize your setup and look into more advanced topics. Our next recommended steps for you are:

- Explore [practical guides](/guides/) on what to monitor, log, track, and investigate after setup
- Extend Sentry to your frontend using one of our [frontend SDKs](/)
- Learn how to [manually capture errors](/usage)
- Continue to [customize your configuration](/configuration)
- Get familiar with [Sentry's product features](/product) like tracing, insights, and alerts


- Find various topics in [Troubleshooting](/troubleshooting)
- [Get support](https://www.sentry.help/en/)
