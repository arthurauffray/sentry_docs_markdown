# Expo


Upload source maps for native Expo releases and EAS Update.


Sentry's React Native SDK works out of the box with Expo applications. To see readable stack traces in the product, you must upload source maps to Sentry. This guide explains how to upload source maps for Expo applications.

## Prerequisites

- [Sign up for an account](https://sentry.io/signup/)
- [Migrate from `sentry-expo` to `@sentry/react-native`](/platforms/react-native/migration/sentry-expo/)
- [Set up Sentry React Native SDK](/platforms/react-native/manual-setup/expo/) version 5.16.0-alpha.4 or newer


## Common Setup

To upload source maps, the Sentry Expo Plugin and the Sentry Metro Plugin need to be added to the Expo application.

### Add the Sentry Expo Plugin

To ensure bundles and source maps are automatically uploaded during the local and EAS native applications builds, add the `@sentry/react-native/expo` config plugin to the Expo application configuration:

```javascript
      ]
    ]
  }
}
```

```javascript
const { withSentry } = require("@sentry/react-native/expo");

const config = {
  name: "Expo Example",
  slug: "expo-example",
};

module.exports = withSentry(config, {
  url: "https://sentry.io/",
  // Use SENTRY_AUTH_TOKEN env to authenticate with Sentry.
  project: "YOUR_PROJECT",
  organization: "YOUR_ORG",
});
```

```typescript


const config: ExpoConfig = {
  name: "Expo Example",
  slug: "expo-example",
};

export default withSentry(config, {
  url: "https://sentry.io/",
  // Use SENTRY_AUTH_TOKEN env to authenticate with Sentry.
  project: "YOUR_PROJECT",
  organization: "YOUR_ORG",
});
```

> **Note:** `npx expo install` adds the bare `@sentry/react-native` to the plugins array. Both `@sentry/react-native` and `@sentry/react-native/expo` are valid plugin paths. Expo resolves them the same way.

Add auth token to your environment:

```bash
# DO NOT COMMIT YOUR AUTH TOKEN
export SENTRY_AUTH_TOKEN=___ORG_AUTH_TOKEN___
```


### Add the Sentry Metro Plugin

To ensure unique Debug IDs are assigned to the generated bundles and source maps, add the Sentry Metro Plugin to the configuration:

```javascript
// const { getDefaultConfig } = require("expo/metro-config");
const { getSentryExpoConfig } = require("@sentry/react-native/metro");

// const config = getDefaultConfig(__dirname);
const config = getSentryExpoConfig(__dirname);

module.exports = config;
```


## Automatic Upload for Release

When the Sentry Expo Plugin `@sentry/react-native/expo` and the Sentry Metro Plugin are added to your application configuration, source maps for the native builds are uploaded automatically during EAS Builds and when building the native application release locally using `npx expo prebuild`. Because symbolication is already handled by the Metro dev server, automatic uploading of source maps for debug builds is disabled.

## Manual Upload for EAS Updates

To upload source maps for EAS Updates and `npx expo export`, set up the Sentry Expo Plugin, the Sentry Metro plugin and execute the `@sentry/expo-upload-sourcemaps` command.

### Create Update

To create an update for the application use the following command:

```bash
# npx expo export --dump-sourcemap
eas update
```

### Upload Source Maps

To upload source maps for all platforms use the following command:

```bash
SENTRY_AUTH_TOKEN=___ORG_AUTH_TOKEN___ \
npx @sentry/expo-upload-sourcemaps dist
```

To upload source maps without expo plugin (bare workflow):

```bash
SENTRY_AUTH_TOKEN=___ORG_AUTH_TOKEN___ \
SENTRY_PROJECT=YOUR_PROJECT \
SENTRY_ORG=YOUR_ORG \
SENTRY_URL=https://sentry.io/ \
npx @sentry/expo-upload-sourcemaps dist
```

> **Note:** The `@sentry/expo-upload-sourcemaps` package is available starting with `@sentry/react-native` 8.9.0. If you are on an older version, invoke the bin bundled with the SDK instead:
>
> ```bash
> npx --package=@sentry/react-native sentry-expo-upload-sourcemaps dist
> ```
>
> Both forms produce identical results; the scoped package is preferred for new setups.


#### Notes

- `dist` is the default output directory of `eas update`.
- Sentry Org, Sentry Project, and Sentry Url will be loaded from the expo plugin config (app.json / app.config.js) if the environment variable isn't set.
- Uploaded source maps have no associated releases. This is expected as updates can apply to multiple releases.

## Notes

For a guide on how to manually upload source maps for Expo application releases, see the [Expo (Advanced)](/platforms/react-native/sourcemaps/uploading/expo-advanced/) source maps docs.
