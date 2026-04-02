# Build Options


Learn about configuration options used in your Next.js configuration to control your app's build process.


The Sentry Next.js SDK supports automatic code injection and source map upload during your app's build process using the `withSentryConfig` wrapper in your Next.js configuration file (`next.config.js` or `next.config.mjs`). For information on updating the configuration, see the [Manual Setup guide](/platforms/javascript/guides/nextjs/manual-setup/#configure).

## Available Options


## Core Options


The slug of the Sentry organization associated with the app.


The slug of the Sentry project associated with the app.


The authentication token to use for all communication with Sentry. Can be obtained from https://sentry.io/orgredirect/organizations/:orgslug/settings/auth-tokens/.


The base URL of your Sentry instance. Use this if you are using a self-hosted or Sentry instance other than sentry.io.


">

Headers added to every outgoing network request.


If set to true, internal plugin errors and performance data will be sent to Sentry.

At Sentry we like to use Sentry ourselves to deliver faster and more stable products. We're very careful of what we're sending. We won't collect anything other than error and high-level performance data. We will never collect your code or any details of the projects in which you're using this plugin.


Suppresses all Sentry SDK build logs.


Prints additional debug information about the SDK and uploading source maps when building the application.


 void">

A callback function that will be invoked when errors occur during the Sentry build process. This is particularly useful for gracefully handling CI/CD pipeline failures when there are connectivity issues.
You can optionally re-throw the error to fail the build process.

```javascript
withSentryConfig(nextConfig, {
  // ... other options
  errorHandler: (error) => {
    console.warn("Sentry build error occurred:", error);
    // Optionally, you can still fail the build by re-throwing the error
    // throw error;
  },
});
```


## Source Maps Options


Disable any functionality related to source maps.


A glob or an array of globs that specifies the build artifacts that should be uploaded to Sentry. If not specified, the plugin will try to upload all JavaScript files and source map files created during build.

The globbing patterns follow the implementation of the `glob` package.


A glob or an array of globs that specifies which build artifacts should not be uploaded to Sentry.


Toggle whether generated **client-side** source maps within your Next.js build folder will be automatically deleted after being uploaded to Sentry. When enabled, source maps in `.next/static/` are deleted but **server-side source maps** (in `.next/server/`) are intentionally kept because:

- They are required for server-side error reporting at runtime.
- They are not a security concern since they are not publicly accessible to users.

To customize which files are deleted after upload (for example, to include additional paths), use the `sourcemaps.filesToDeleteAfterUpload` option instead.


An array of glob patterns that specifies which source map files will be deleted after being uploaded to Sentry. When set, this overrides the default deletion behavior of `deleteSourcemapsAfterUpload`.

Use this option when you need fine-grained control over which source maps are deleted. Make sure to also enable [hidden source maps](https://webpack.js.org/configuration/devtool/) for any files you plan to delete, otherwise your build output will contain broken `sourceMappingURL` references.

```javascript
withSentryConfig(nextConfig, {
  sourcemaps: {
    filesToDeleteAfterUpload: [".next/static/**/*.map"],
  },
});
```


## Release Options


Unique identifier for the release you want to create. Defaults to automatically detecting a value for your environment.


Whether the plugin should create a release on Sentry during the build.


Whether the Sentry release should be automatically finalized after the build ends.


Unique identifier for the distribution, used to further segment your release. Usually your build number.


## Bundle Size Optimizations


If set to `true`, the Sentry SDK will attempt to tree-shake any debugging code within itself during the build.


If set to `true`, the Sentry SDK will attempt to tree-shake code related to tracing and performance monitoring.

**Notice:** Do not enable this when using any performance monitoring-related SDK features.


## Next.js Specific Options


Include Next.js-internal code and code from dependencies when uploading source maps.


  If you find that there are some frames in your client-side stack traces that
  aren't getting source-mapped even when most others are, the issue might be
  that those frames are from files in `static/chunks/` rather than
  `static/chunks/pages/`. By default, such files aren't uploaded because the
  majority of the files in `static/chunks/` only contain Next.js or third-party
  code. To upload all of the files and source maps, including ones from
  third-party packages, set the `widenClientFileUpload` option to `true`.


Note: Enabling this option can lead to longer build times.


> **Note:** This feature requires **Next.js version 11+** and doesn't currently work with self-hosted Sentry instances.

Tunnel Sentry requests through this route on your Next.js server to prevent ad-blockers from blocking Sentry events from being sent.

This option can be set to:

- `true` for auto-generated routes, which are unpredictable and change with each deployment.
- A custom static string path like `/error-monitoring`.

Learn more about tunneling in the [troubleshooting section](/troubleshooting/#dealing-with-ad-blockers).


  If you're using Turbopack, client-side event recording will fail if your
  Next.js middleware intercepts the configured tunnel route. To fix this, set
  the route to a fixed string (like `/error-monitoring`) and add a negative
  matcher like `(?!error-monitoring)` in your middleware to exclude the tunnel
  route. If you're not using Turbopack, Sentry will automatically skip the
  tunnel route in your middleware.


> **Version support:** You can use this option with Next.js version 15.4.1 and later.

Enables the use of the [`runAfterProductionCompile` hook from Next.js](https://nextjs.org/docs/architecture/nextjs-compiler#runafterproductioncompile) to upload sourcemaps after the build is completed.

- This option is set to `true` by default for Turbopack as there are no alternative ways to upload sourcemaps here.
- This option is set to `false` for Webpack as the default behavior is to upload sourcemaps during the build process using the [Sentry Webpack Plugin](https://github.com/getsentry/sentry-javascript-bundler-plugins).

**Important:** Enabling this option will mutate your Next.js build output by injecting [Debug IDs](/platforms/javascript/guides/nextjs/sourcemaps/troubleshooting_js/debug-ids/) via the Sentry CLI. If you are relying on any sort of integrity hashes for your build artifacts, you will need to disable this option.


_Available since version 10.34.0._

> **App Router only:** `routeManifestInjection` option is only supported in the App Router.

Controls injection and filtering of the route manifest in the client bundle.

The route manifest is a build-time generated mapping of your Next.js App Router routes that enables Sentry to group transactions by parameterized route names (for example, `/users/:id` instead of `/users/123` or `/users/456`).

You can set this option to `false` to disable the route manifest injection.

**Disable this option if:**

- You want to minimize client bundle size
- You're experiencing build issues related to route scanning
- You prefer raw URLs in transaction names

You can also pass in an object with an `exclude` property to control which routes should be excluded from the route manifest. The `exclude` property accepts an array of strings or regular expressions, or a function that returns `true` to exclude a route.

```javascript
withSentryConfig(nextConfig, {
  // Exclude specific routes using an array of strings or RegExps
  routeManifestInjection: {
    exclude: ["/api/health", "/api/excluded/[parameter]", /^\/internal\//],
  },
});
```

```javascript
withSentryConfig(nextConfig, {
  // Or use a function for dynamic exclusion
  routeManifestInjection: {
    exclude: (route) => route.includes("/excluded"),
  },
});
```

Excluded routes will appear as raw URLs in transaction names instead of parameterized routes.

**Use `exclude` if:**

- You want to hide internal or unreleased routes from appearing in the client bundle
- You want to reduce bundle size by excluding routes that don't benefit from parameterized grouping (for example, static routes with no dynamic segments)


## Next.js Webpack Options

> **Note:** These options only take effect if you're using Webpack. If you're using
>   Turbopack, these options will have no effect.


Automatically instrument Next.js data fetching methods and Next.js API routes with error and performance monitoring.


Automatically instrument Next.js middleware with error and performance monitoring.


Automatically instrument components in the `app` directory with error monitoring.


">
Exclude specific server-side API routes or pages from automatic Sentry instrumentation during build time.
This option takes an array of strings or regular expressions and affects pages in the `pages` and `app` directories.

When defining routes, note the following:

- Specify pages as routes and not as file system paths. For example, write `/animals` instead of `pages/animals/index.js`.
- Make sure that any provided string matches the route exactly, has a leading slash, and doesn't have a trailing slash.

```javascript
webpack.excludeServerRoutes: [
  "/some/excluded/route",
  "/excluded/route/with/[parameter]",
  /^\/route\/beginning\/with\/some\/prefix/,
  /\/routeContainingASpecificPathSegment\/?/,
];
```


Automatically create cron monitors in Sentry for your Vercel Cron Jobs if configured via `vercel.json`.


  Pass configuration options directly to the [Sentry Webpack
  Plugin](https://www.npmjs.com/package/@sentry/webpack-plugin) that ships with
  the Sentry Next.js SDK. If `withSentryConfig` doesn't provide the option you
  need to modify, you may override the `sentryWebpackPluginOptions` using this
  option.
  > **Important:** This option is considered unstable, and its API may change in a breaking way
>     in any release.


Enables React component name tracking. When enabled, it annotates React components with data attributes that allow Sentry to track which components users interacted with in features like Session Replay and breadcrumbs.


A list of React component names to exclude from component annotation.


Configuration options for tree shaking. Refer to the [tree shaking documentation](/platforms/javascript/guides/nextjs/configuration/tree-shaking) for more details.


## Experimental Turbopack Options

> **Warning:** These options are experimental and require **Next.js 16+**. Their API may
>   change in future releases.


_Available since version 10.43.0._

Enables React component name annotation for Turbopack builds. This is the Turbopack equivalent of [`webpack.reactComponentAnnotation`](#webpackreactcomponentannotationenabled).

When enabled, React components are annotated with `data-sentry-component`, `data-sentry-element`, and `data-sentry-source-file` attributes at build time. These attributes allow Sentry to identify which components users interacted with in [Session Replay](/platforms/javascript/guides/nextjs/session-replay/) and [breadcrumbs](/platforms/javascript/guides/nextjs/enriching-events/breadcrumbs/).

```javascript

export default withSentryConfig(nextConfig, {
  _experimental: {
    turbopackReactComponentAnnotation: {
      enabled: true,
    },
  },
});
```


A list of React component names to exclude from annotation in Turbopack builds.

```javascript

export default withSentryConfig(nextConfig, {
  _experimental: {
    turbopackReactComponentAnnotation: {
      enabled: true,
      ignoredComponents: ["SensitiveForm", "InternalDebugPanel"],
    },
  },
});
```


_Available since version 10.41.0._

Application key used by [`thirdPartyErrorFilterIntegration`](/platforms/javascript/configuration/filtering/#using-thirdpartyerrorfilterintegration) to distinguish first-party code from third-party code in Turbopack builds. This is the Turbopack equivalent of setting `applicationKey` via the Sentry Webpack Plugin.

When set, a Turbopack loader injects `_sentryModuleMetadata` into every first-party module, enabling the `thirdPartyErrorFilterIntegration` to filter errors from browser extensions, injected scripts, and third-party widgets.

The value must match the `filterKeys` array in your `thirdPartyErrorFilterIntegration` configuration.

```javascript {filename:next.config.ts}

export default withSentryConfig(nextConfig, {
  _experimental: {
    turbopackApplicationKey: "my-nextjs-app",
  },
});
```

```javascript {filename:instrumentation-client.ts}

Sentry.init({
  integrations: [
    Sentry.thirdPartyErrorFilterIntegration({
      filterKeys: ["my-nextjs-app"],
      behaviour: "drop-error-if-exclusively-contains-third-party-frames",
    }),
  ],
});
```
