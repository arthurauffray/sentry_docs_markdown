# Google Cloud Functions


Learn how to manually set up Sentry in your Google Cloud Functions and capture your first errors.


> **Note:** This guide is for `@sentry/google-cloud-serverless` version `8.0.0` and up.

> **Using Cloud Functions for Firebase?:** If you're using [Cloud Functions for
>   Firebase](https://firebase.google.com/docs/functions), see our dedicated
>   [Firebase guide](/platforms/javascript/guides/firebase/) for a simpler setup
>   using `@sentry/node`.

<!-- Platform-specific content: getting-started-prerequisites -->


## Step 1: Install

Choose the features you want to configure, and this guide will show you how:


**Want to learn more about these features?**


### Install the Sentry SDK

Run the command for your preferred package manager to add the Sentry SDK to your application:

<!-- Platform-specific content: getting-started-install -->


## Step 2: Configure

Make sure to initialize Sentry at the top of your function code and wrap each function with the appropriate helper. Select the tab that matches the kind of function you're using (HTTP, Background, or CloudEvent):

<!-- Platform-specific content: getting-started-config -->


## Step 3: Add Readable Stack Traces With Source Maps (Optional)

<!-- Platform-specific content: getting-started-sourcemaps-short-version -->


## Step 4: Verify Your Setup

Let's test your setup and confirm that Sentry is working correctly and sending data to your Sentry project.

### Issues

First, let's verify that Sentry captures errors and creates issues in your Sentry project. Add an intentional error in your function:

```javascript
exports.helloHttp = Sentry.wrapHttpFunction((req, res) => {
  throw new Error("Sentry Test Error - This is intentional!");
});
```

```javascript
exports.helloBackground = Sentry.wrapBackgroundFunction(
  (data, context, callback) => {
    throw new Error("Sentry Test Error - This is intentional!");
  }
);
```

```javascript
exports.helloEvents = Sentry.wrapCloudEventFunction((context, callback) => {
  throw new Error("Sentry Test Error - This is intentional!");
});
```


### Tracing
To test tracing, wrap your code in a span:

```javascript
exports.helloHttp = Sentry.wrapHttpFunction(async (req, res) => {
  await Sentry.startSpan(
    { op: "test", name: "My First Test Transaction" },
    async () => {
      // Simulate some work
      await new Promise((resolve) => setTimeout(resolve, 100));
    }
  );

  res.status(200).send("Success!");
});
```

```javascript
exports.helloBackground = Sentry.wrapBackgroundFunction(
  async (data, context) => {
    await Sentry.startSpan(
      { op: "test", name: "My First Test Transaction" },
      async () => {
        // Simulate some work
        await new Promise((resolve) => setTimeout(resolve, 100));
      }
    );
  }
);
```

```javascript
exports.helloEvent = Sentry.wrapCloudEventFunction(async (context) => {
  await Sentry.startSpan(
    { op: "test", name: "My First Test Transaction" },
    async () => {
      // Simulate some work
      await new Promise((resolve) => setTimeout(resolve, 100));
    }
  );
});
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

At this point, you should have integrated Sentry into your Google Cloud Platform functions, which should already be sending data to your Sentry project.

Now's a good time to customize your setup and look into more advanced topics. Our next recommended steps for you are:

- Explore [practical guides](/guides/) on what to monitor, log, track, and investigate after setup
- Continue to [customize your configuration](/configuration)
- Learn how to [manually capture errors](/usage)
- Get familiar with [Sentry's product features](/product/) like tracing, insights, and alerts


- Find various topics in [Troubleshooting](/troubleshooting)
- [Get support](https://sentry.zendesk.com/hc/en-us/)
