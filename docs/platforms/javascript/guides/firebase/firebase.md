# Cloud Functions for Firebase


Learn how to set up Sentry in your Cloud Functions for Firebase project and capture your first errors.


<!-- Platform-specific content: getting-started-primer -->


[Cloud Functions for Firebase](https://firebase.google.com/docs/functions) let you automatically run backend code in response to events triggered by Firebase features and HTTPS requests. Sentry's Node SDK works out of the box with Cloud Functions for Firebase.

## What's Instrumented

The Sentry SDK includes a built-in [Firebase integration](/configuration/integrations/firebase) that automatically instruments:

- **Cloud Functions** - HTTP functions, background functions, and event triggers
- **[Firestore](https://firebase.google.com/docs/firestore)** - Database operations like reads, writes, and queries are instrumented out of the box

This integration is enabled by default, so you get automatic performance monitoring and error tracking without any additional configuration.

<!-- Platform-specific content: getting-started-prerequisites -->


## Install

Choose the features you want to configure, and this guide will show you how:


**Want to learn more about these features?**


### Install the Sentry SDK


Run the command for your preferred package manager to add the Sentry SDK to your Firebase Functions project:


```bash
npm install @sentry/node --save
```

```bash
yarn add @sentry/node
```

```bash
pnpm add @sentry/node
```


```bash
npm install @sentry/node @sentry/profiling-node --save
```

```bash
yarn add @sentry/node @sentry/profiling-node
```

```bash
pnpm add @sentry/node @sentry/profiling-node
```


## Configure


Create an initialization file (for example, `instrument.js`) that imports and initializes Sentry.


```javascript
const Sentry = require("@sentry/node");

Sentry.init({
  dsn: "YOUR_DSN_HERE",

  // Adds request headers and IP for users, for more info visit:
  // https://docs.sentry.io/platforms/javascript/guides/firebase/configuration/options/#sendDefaultPii
  sendDefaultPii: true,
  // 

  // Add Tracing by setting tracesSampleRate
  // Set tracesSampleRate to 1.0 to capture 100% of transactions
  // We recommend adjusting this value in production
  // Learn more at
  // https://docs.sentry.io/platforms/javascript/configuration/options/#traces-sample-rate
  tracesSampleRate: 1.0,
  // 
  // 

  // Set profilesSampleRate to 1.0 to profile 100% of sampled transactions.
  // This is relative to tracesSampleRate
  profilesSampleRate: 1.0,
  // 
  // 
  // Enable logs to be sent to Sentry
  enableLogs: true,
  // 
});
```


Import the initialization file at the very top of your functions entry point (for example, `index.js`), before any other imports:

> **Note:** It's important that you import the initialization file **before** any other `require`
>   calls, including Firebase imports. This ensures Sentry can properly instrument
>   all modules.


```javascript
require("./instrument"); // Require Sentry initialization first

const { onRequest } = require("firebase-functions/https");
const { onDocumentCreated } = require("firebase-functions/firestore");
const admin = require("firebase-admin");

admin.initializeApp();

// HTTP function - automatically instrumented
exports.helloWorld = onRequest(async (request, response) => {
  response.send("Hello from Firebase!");
});

// Firestore trigger - automatically instrumented
exports.onUserCreated = onDocumentCreated("users/{userId}", async (event) => {
  const userId = event.params.userId;
  // Your logic here
});
```


### Add Readable Stack Traces With Source Maps (Optional)

<!-- Platform-specific content: getting-started-sourcemaps-short-version -->


## Verify Your Setup

Let's test your setup and confirm that Sentry is working correctly and sending data to your Sentry project.

### Issues


Add a test function that throws an error to verify Sentry is capturing errors:


```javascript
require("./instrument"); // Import Sentry initialization first
const { onRequest } = require("firebase-functions/https");

exports.testSentry = onRequest(async (request, response) => {
  throw new Error("Sentry Test Error - This is intentional!");
});
```


Deploy your functions and trigger the test endpoint:


```bash
firebase deploy --only functions
curl https://<region>-<project-id>.cloudfunctions.net/testSentry
```


### Tracing


Firebase Functions are automatically instrumented for tracing. You can also create custom spans:


```javascript
require("./instrument");
const Sentry = require("@sentry/node");
const { onRequest } = require("firebase-functions/https");

exports.tracedFunction = onRequest(async (request, response) => {
  await Sentry.startSpan({ op: "task", name: "My Custom Task" }, async () => {
    // Simulate some work
    await new Promise((resolve) => setTimeout(resolve, 100));
  });

  response.send("Done!");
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

At this point, you should have integrated Sentry into your Cloud Functions for Firebase project.

Now's a good time to customize your setup and look into more advanced topics:

- Explore [practical guides](/guides/) on what to monitor, log, track, and investigate after setup
- Continue to [customize your configuration](/configuration)
- Learn how to [manually capture errors](/usage)
- Get familiar with [Sentry's product features](/product/) like tracing, insights, and alerts


- Find various topics in [Troubleshooting](/troubleshooting)
- [Get support](https://www.sentry.help/en/)
