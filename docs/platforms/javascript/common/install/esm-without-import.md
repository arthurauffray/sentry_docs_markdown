# ESM without CLI Flag


Learn about running Sentry in an ESM application, without the --import flag.


> **Note:** Are you unsure if you should use this installation method? Review our
>   [installation methods](../).

When running your application in ESM mode, you will most likely want to [follow the ESM instructions](/install/esm). However, if you want to avoid using the `--import` command line option, for example if you have no way of configuring a CLI flag, you can also follow an alternative setup that involves importing the `instrument.mjs` file directly in your application.

> **Restrictions of this installation method:** This installation method has the fundamental restriction that only native Node.js APIs can be instrumented (such as `fetch` and the `http` module).
>
> As a result, the Sentry SDK will not capture data from database calls, queues, ORMs, third-party libraries, or other framework-specific data.
>
> We recommend using this only if the `--import` flag is not an option for you.

You need to create a file named `instrument.mjs` that imports and initializes Sentry:

```javascript {filename: instrument.mjs}

// Ensure to call this before importing any other modules!
Sentry.init({
  dsn: "YOUR_DSN_HERE",

  // Add Tracing by setting tracesSampleRate
  // We recommend adjusting this value in production
  tracesSampleRate: 1.0,
});
```

You need to import the `instrument.mjs` file before importing any other modules in your application. This is necessary to ensure that Sentry can automatically instrument all modules in your application:

```javascript
// Import this first!

// Now import other modules

// Your application code goes here
```
