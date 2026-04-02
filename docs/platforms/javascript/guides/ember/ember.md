# Ember


Learn how to set up Sentry in your Ember application and capture your first errors.


<!-- Platform-specific content: getting-started-prerequisites -->


## Step 1: Install

### Install the Sentry SDK

Run the command for your preferred package manager to add the Sentry SDK to your application:

<!-- Platform-specific content: getting-started-install -->


## Step 2: Configure

Choose the features you want to configure, and this guide will show you how:


**Want to learn more about these features?**


### Initialize the SDK

Configuration should happen as early as possible in your application's lifecycle. Add the following to your `app/app.js` file:

```javascript


Sentry.init({
  dsn: "YOUR_DSN_HERE",

  // Adds request headers and IP for users, for more info visit:
  // https://docs.sentry.io/platforms/javascript/guides/ember/configuration/options/#sendDefaultPii
  sendDefaultPii: true,

  // -replay
  integrations: [
    Sentry.replayIntegration(),
    // -feedback
    Sentry.feedbackIntegration({
      // Additional SDK configuration goes in here, for example:
      colorScheme: "system",
    }),
    // -feedback
  ],
  // -replay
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

export default class App extends Application {
  modulePrefix = config.modulePrefix;
  podModulePrefix = config.podModulePrefix;
  Resolver = Resolver;
}
```

## Step 3: Add Readable Stack Traces With Source Maps (Optional)

<!-- Platform-specific content: getting-started-sourcemaps-short-version -->


## Step 4: Avoid Ad Blockers With Tunneling (Optional)

<!-- Platform-specific content: getting-started-tunneling -->


## Step 5: Verify Your Setup

Let's test your setup and confirm that Sentry is working correctly and sending data to your Sentry project.

### Issues

To verify that Sentry captures errors and creates issues in your Sentry project, add the following test button to one of your templates, which will trigger an error that Sentry will capture when you click it:

```handlebars
{{! rest of your page }}
<button type="button" {{on "click" this.throwTestError}}>
  Test Sentry Error
</button>
```

Next, add the corresponding action to your controller or component:

```javascript


export default class ApplicationController extends Controller {
  @action
  throwTestError() {
    throw new Error("Sentry Test Error");
  }
}
```


  Open the page in a browser and click the button to trigger a frontend error.


<!-- Platform-specific content: getting-started-browser-sandbox-warning -->


### Tracing
To test your tracing configuration, update the previous code snippet to start a trace to measure the time it takes to execute your code:

```javascript {3,8-12}


export default class ApplicationController extends Controller {
  @action
  throwTestError() {
    Sentry.startSpan({ op: "test", name: "Example Span" }, () => {
      setTimeout(() => {
        throw new Error("Sentry Test Error");
      }, 99);
    });
  }
}
```

Open the page in a browser and click the button to trigger a frontend error and a trace.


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

Now, head over to your project on [Sentry.io](https://sentry.io) to view the collected data (it takes a couple of moments for the data to appear).


**Need help locating the captured errors in your Sentry project?**


## Next Steps

At this point, you should have integrated Sentry into your Ember application and should already be sending data to your Sentry project.

Now's a good time to customize your setup and look into more advanced topics.
Our next recommended steps for you are:

- Explore [practical guides](/guides/) on what to monitor, log, track, and investigate after setup
- Learn how to [manually capture errors](/platforms/javascript/guides/ember/usage/)
- Continue to [customize your configuration](/platforms/javascript/guides/ember/configuration/)
- Get familiar with [Sentry's product features](/product/) like tracing, insights, and alerts


- Find various topics in [Troubleshooting](/platforms/javascript/guides/ember/troubleshooting/)
- [Get support](https://sentry.zendesk.com/hc/en-us/)
