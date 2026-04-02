# Build Options


Learn about the build-time configuration options available for the SvelteKit SDK.


The Sentry SvelteKit SDK supports automatic code instrumentation and source map upload during your app's build process using the `sentrySvelteKit` Vite plugins in your `vite.config.(js|ts)` file.

## Available Options


## General Options

These options can be set on the root level of the `sentrySvelteKit` configuration object. Most of them are relevant for the source map upload process.


  The slug of the Sentry organization associated with the app.


  The slug of the Sentry project associated with the app.


  The authentication token to use for all communication with Sentry. Can be obtained from https://sentry.io/orgredirect/organizations/:orgslug/settings/auth-tokens/.


  The base URL of your Sentry instance. Only relevant if you're using a self-hosted or Sentry instance other than sentry.io.


  By default, `sentrySvelteKit` will try to detect your SvelteKit adapter to configure the source maps upload correctly. If you're not using one of the [supported adapters](/platforms/javascript/guides/sveltekit/) or the wrong one is detected, you can override the adapter detection using the `adapter` option.


## Source Maps Options


Disable automatic source maps upload by setting `autoUploadSourceMaps` to `false`.


## Auto-Instrumentation Options

The SDK primarily uses [SvelteKit's hooks](https://kit.svelte.dev/docs/hooks) to collect error and performance data. However, SvelteKit doesn't yet offer a hook for universal or server-only `load` function calls. Therefore, the SDK uses a Vite plugin to auto-instrument `load` functions so that you don't have to manually add a Sentry wrapper to each function.

Auto-instrumentation is enabled by default when you add the `sentrySvelteKit()` function call to your `vite.config.(js|ts)`.
However, you can customize the behavior or disable it entirely.

> **Note:** The SDK will only auto-instrument `load` functions in `+page` or `+layout`
>   files that don't contain any Sentry-related code. If you have custom Sentry
>   code in these files, you'll have to [manually add a Sentry
>   wrapper](/platforms/javascript/guides/sveltekit/apis/#load-function-instrumentation)
>   to your `load` functions.


Set `autoInstrument` to `false` to disable auto-instrumentation of any `load` functions. You can still [manually instrument](/platforms/javascript/guides/sveltekit/apis/#load-function-instrumentation) specific `load` functions.

```javascript {7}


export default {
  plugins: [
    sentrySvelteKit({
      autoInstrument: false;
    }),
    sveltekit(),
  ],
  // ... rest of your Vite config
};
```

Alternatively, you can provide `autoInstrument` with an object to customize which `load` functions should be instrumented.


Set to `false` to disable auto-instrumentation of `load` functions inside `+page.(js|ts)` or `+layout.(js|ts)`.

```javascript {7-10}


export default {
  plugins: [
    sentrySvelteKit({
      autoInstrument: {
        load: false,
      },
    }),
    sveltekit(),
  ],
  // ... rest of your Vite config
};
```


Set to `false` to disable auto-instrumentation of server-only `load` functions inside `+page.server.(js|ts)` or `+layout.server.(js|ts)`.

```javascript {7-10}


export default {
  plugins: [
    sentrySvelteKit({
      autoInstrument: {
        serverLoad: false,
      },
    }),
    sveltekit(),
  ],
  // ... rest of your Vite config
};
```
