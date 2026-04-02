# Astro on Cloudflare


Learn how to instrument your Astro app on Cloudflare Workers and capture your first errors.


## Prerequisites

You need:

- A Sentry [account](https://sentry.io/signup/) and [project](/product/projects/)
- Your application up and running
- Astro `3.0.0` or above
- `@astrojs/cloudflare` v12
- `@sentry/astro` v10.40.0 or above

If you're using Cloudflare Pages (not Workers), see the section below for
setup instructions. We recommend migrating to Cloudflare Workers for better
Sentry integration and full feature support.


For Cloudflare Pages, you need to manually set up the `@sentry/cloudflare` SDK using the Pages middleware.

1. Install both SDKs:

```bash
npm install @sentry/astro @sentry/cloudflare
```

```bash
yarn add @sentry/astro @sentry/cloudflare
```

```bash
pnpm add @sentry/astro @sentry/cloudflare
```

2. Add the Sentry Astro integration to your `astro.config.mjs`:

```javascript


export default defineConfig({
  adapter: cloudflare(),
  integrations: [sentry()],
});
```

3. Create a `_middleware.js` file in your [`functions` directory](https://developers.cloudflare.com/pages/functions/) (Cloudflare Pages [middleware](https://developers.cloudflare.com/pages/functions/middleware/)). Create the directory in the root of your project if it doesn't already exist, then create the file and import and initialize the Sentry Cloudflare SDK:


```javascript

export const onRequest = [
  // Make sure Sentry is the first middleware
  Sentry.sentryPagesPlugin((context) => ({
    dsn: "YOUR_DSN_HERE",
    sendDefaultPii: true,
    tracesSampleRate: 1.0,
  })),
  // Add more middlewares here
];
```

4. Make sure to [configure Cloudflare for Sentry](/platforms/javascript/guides/cloudflare/#wrangler-configuration).


## Step 1: Install


**Want to learn more about these features?**
