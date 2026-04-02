# Rollup


Upload your source maps with the Sentry Rollup Plugin.


> **Note:** This guide assumes you're using a **Sentry SDK version `7.47.0` or higher**. If you're on an older version and you want to upload source maps, we recommend upgrading your SDK to the newest version.

You can use the Sentry Rollup plugin to automatically create releases and upload source maps to Sentry when bundling your app.

## Automatic Setup

The easiest way to configure source map uploading with rollup is by using the Sentry Wizard:

```bash
npx @sentry/wizard@latest -i sourcemaps
```

The wizard will guide you through the following steps:

- Logging into Sentry and selecting a project
- Installing the necessary Sentry packages
- Configuring your build tool to generate and upload source maps
- Configuring your CI to upload source maps


If you'd rather manually configure source map uploading with the CLI, follow the steps below.

## Manual Setup

Install the Sentry Rollup plugin:

```bash
npm install @sentry/rollup-plugin --save-dev
```

```bash
yarn add @sentry/rollup-plugin --dev
```

```bash
pnpm add @sentry/rollup-plugin --save-dev
```

### Configuration

To upload source maps you have to configure an [Organization Token](https://sentry.io/orgredirect/organizations/:orgslug/settings/auth-tokens/).

Alternatively, you can also use a [Personal Token](https://sentry.io/orgredirect/organizations/:orgslug/settings/account/api/auth-tokens/), with the "Project: Read & Write" and "Release: Admin" permissions.

Auth tokens can be passed to the plugin explicitly with the `authToken` option, with a `SENTRY_AUTH_TOKEN` environment variable, or with an `.env.sentry-build-plugin` file (don't forget to add it to your `.gitignore` file, as this is sensitive data) in the working directory when building your project.
We recommend you add the auth token to your CI/CD environment as an environment variable.

Learn more about configuring the plugin in our [Sentry Rollup Plugin documentation](https://www.npmjs.com/package/@sentry/rollup-plugin).


```bash
SENTRY_AUTH_TOKEN=___ORG_AUTH_TOKEN___
```

Example:

```javascript

export default {
  output: {
    sourcemap: "hidden", // Source map generation must be turned on ("hidden", true, etc.)
  },
  plugins: [
    // Put the Sentry rollup plugin after all other plugins
    sentryRollupPlugin({
      org: "YOUR_ORG",
      project: "YOUR_PROJECT",
      authToken: process.env.SENTRY_AUTH_TOKEN,
      sourcemaps: {
        // As you're enabling client source maps, you probably want to delete them after they're uploaded to Sentry.
        // Set the appropriate glob pattern for your output folder - some glob examples below:
        filesToDeleteAfterUpload: ["./**/*.map", ".*/**/public/**/*.map", "./dist/**/client/**/*.map"]
      }
    }),
  ],
};
```

> **Warning:** Generating source maps **may expose them to the public**, potentially causing your
>   source code to be leaked. You can prevent this by configuring your server to
>   deny access to `.js.map` files, or by using [Sentry Rollup Plugin's
>   `sourcemaps.filesToDeleteAfterUpload`](https://www.npmjs.com/package/@sentry/rollup-plugin#sourcemapsfilestodeleteafterupload)
>   option to delete source maps after they've been uploaded to Sentry.
