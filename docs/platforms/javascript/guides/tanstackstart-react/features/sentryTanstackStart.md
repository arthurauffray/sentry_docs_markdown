# sentryTanstackStart


Learn about the sentryTanstackStart Vite plugin.


_Available since version 10.35.0._

The `sentryTanstackStart` Vite plugin simplifies source map configuration for TanStack Start applications. It automatically handles source map generation and upload to Sentry during production builds.

## Usage

To automatically upload source maps, you need to provide your Sentry auth token, organization, and project slugs in your Vite configuration. The plugin then, by default, automatically enables hidden source maps and deletes `.map` files after upload.


**Make sure you add your auth token to your CI, if you are using one to deploy your application.**

Add your auth token to your environment:

```bash
SENTRY_AUTH_TOKEN=___ORG_AUTH_TOKEN___
```

**Using environment variables in Vite configs**

Vite doesn't automatically load `.env` files into `process.env` when evaluating the config file. If you store your auth token in a `.env` file and want to access it via `process.env.SENTRY_AUTH_TOKEN`, use Vite's [`loadEnv`](https://vite.dev/guide/api-javascript#loadenv) helper:

```javascript

export default defineConfig(({ mode }) => {
  const env = loadEnv(mode, process.cwd(), "");

  return {
    plugins: [
      sentryVitePlugin({
        authToken: env.SENTRY_AUTH_TOKEN,
        // ...
      }),
    ],
  };
});
```

Alternatively, use a `.env.sentry-build-plugin` file, which the Sentry plugin reads automatically.


Configure `sentryTanstackStart` in your vite.config.ts:

```typescript


export default defineConfig({
  plugins: [
    tanstackStart(),
    // other plugins - sentryTanstackStart should be last
    sentryTanstackStart({
      org: "YOUR_ORG",
      project: "YOUR_PROJECT",
      authToken: process.env.SENTRY_AUTH_TOKEN,
    }),
  ],
});
```

> **Note:** Source map upload **only** works when `org`, `project`, and `authToken` are
>   all configured. Without these options, source maps will not be uploaded to
>   Sentry.

## Configuration Options

The plugin passes through all options to the underlying [`@sentry/vite-plugin`](/platforms/javascript/sourcemaps/uploading/vite/). See the [Sentry Vite Plugin documentation](/platforms/javascript/sourcemaps/uploading/vite/) for the full list of available options.

Additionally, the plugin automatically instruments all TanStack Start middlewares for tracing by default. To disable this behavior:

```typescript
sentryTanstackStart({
  // ...
  autoInstrumentMiddleware: false,
}),
```
