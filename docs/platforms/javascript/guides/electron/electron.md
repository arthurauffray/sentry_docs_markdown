# Electron


Learn how to manually set up Sentry in your Electron app and capture your first errors.


<!-- Platform-specific content: getting-started-prerequisites -->


## Install

### Install the Sentry SDK


Run the command for your preferred package manager to add the Sentry SDK to your application:


```bash
npm install @sentry/electron --save
```

```bash
yarn add @sentry/electron
```

```bash
pnpm add @sentry/electron
```


## Configure

Choose the features you want to configure, and this guide will show you how:


**Want to learn more about these features?**


You should initialize the SDK in both the `main` process and every `renderer` process you spawn.

### Configure the Main Process


Initialize the SDK in your Electron `main` process as early as possible:


```javascript

Sentry.init({
  dsn: "YOUR_DSN_HERE",
  // 

  // Set tracesSampleRate to 1.0 to capture 100%
  // of transactions for performance monitoring.
  // We recommend adjusting this value in production
  // Learn more at
  // https://docs.sentry.io/platforms/javascript/configuration/options/#traces-sample-rate
  tracesSampleRate: 1.0,
  integrations: [Sentry.startupTracingIntegration()],
  // 
  // 

  // Enable logs to be sent to Sentry
  enableLogs: true,
  // 
});
```


### Configure the Renderer Process


Initialize the SDK in your Electron renderer processes as early as possible. All renderer events are sent through the main process so passing `dsn`, `release` or `environment` to renderer `init` will have no effect.


```javascript

Sentry.init({
  // Adds request headers and IP for users, for more info visit:
  // https://docs.sentry.io/platforms/javascript/guides/electron/configuration/options/#sendDefaultPii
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

  // Set tracesSampleRate to 1.0 to capture 100%
  // of transactions for performance monitoring.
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
  // 

  // Enable logs to be sent to Sentry
  enableLogs: true,
  // 
});
```


### Configure Any Utility Processes


If your app uses utility processes, initialize Sentry in each one.


```javascript

Sentry.init({
  // 
  // Enable logs to be sent to Sentry
  enableLogs: true,
  // 
});
```


> **Capturing errors in the preload context:** 
> 
> 
>
> If your app uses a preload script and `contextIsolation: true`, Sentry can't automatically capture errors that occur in the preload context. To include those, initialize Sentry in your preload script as well:
>
> 
> 
>
> ```javascript
>
> Sentry.init(); // don't forget to add your configuration options
> ```
>
> 
> 
> 

**Did you change the userData directory?**


If you change the `userData` directory used by your app, ensure this change is made before you configure the SDK as this path is used to cache scope and events between application restarts.


```javascript


app.setPath("userData", "~/.config/my-app");
Sentry.init({ dsn: "YOUR_DSN_HERE" });
```


### Using Framework-Specific SDKs


If you're using a framework in your renderers, you can combine the Electron SDK with the framework SDK:


```javascript


init(
  {
    dsn: "YOUR_DSN_HERE",
    integrations: [
      /* integrations */
    ],
    /* Other Electron and React SDK config */
  },
  reactInit
);
```


### Add Readable Stack Traces With Source Maps (Optional)

<!-- Platform-specific content: getting-started-sourcemaps-short-version -->


## Verify Your Setup

Let's test your setup and confirm that Sentry is working correctly.

### Issues


**Main process error**

Add an event listener that throws an error in your main process:


```javascript


app.on("ready", () => {
  throw new Error("Sentry test error in main process");
});
```


**Renderer process error**

Add a test button in one of your HTML pages:


```html
<button id="testError">Break the world</button>

<script src="renderer.js"></script>
```


Then, in your renderer, add the following:


  Finally, start your app and trigger two errors that Sentry will capture: one from the
  main process and one from the renderer.


```javascript
document.getElementById("testError").addEventListener("click", () => {
  throw new Error("Sentry test error in renderer process");
});
```


### Tracing


To test tracing in your renderer, start a trace to measure the time it takes to execute your code.

Then, start your app and trigger two errors that Sentry will capture: one from the main process and one from the renderer. It will also start a trace with the defined name.


```javascript
document.getElementById("testError").addEventListener("click", () => {
  Sentry.startSpan({ op: "test", name: "Renderer test span" }, () => {
    throw new Error("Sentry test error in renderer process");
  });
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

At this point, you should have integrated Sentry into your Electron application and should already be sending data to your Sentry project.

Now's a good time to customize your setup and look into more advanced topics. Our next recommended steps for you are:

- Explore [practical guides](/guides/) on what to monitor, log, track, and investigate after setup
- Continue to [customize your configuration](/configuration)
- Learn how to [manually capture errors](/usage)
- Make use of [Electron-specific features](/features)
- Get familiar with [Sentry's product features](/product/) like tracing, insights, and alerts


- Find various topics in [Troubleshooting](/troubleshooting)
- [Get support](https://www.sentry.help/en/)
