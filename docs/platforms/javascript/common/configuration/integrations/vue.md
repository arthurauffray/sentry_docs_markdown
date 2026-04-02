# Vue


Add error and span instrumentation to Vue applications. (default)


> **Note:** This integration is enabled by default (recommended) but can also be added manually.

_Import name: `Sentry.vueIntegration`_

This integration is enabled by default. If you'd like to modify your default integrations, read [this](./../#modifying-default-integrations).

Adds error and span instrumentation for Vue applications.

## Manual Setup

If the Vue application is not defined from the start, you can add error monitoring for Vue-specific errors later on.
To manually add the integration for late-defined Vue applications:

```javascript

Sentry.init({
  dsn: "YOUR_DSN_HERE",
  // Filter out default `Vue` integration
  integrations: (integrations) =>
    integrations.filter((integration) => integration.name !== "Vue"),
});

// Sometimes later
const app = createApp({
  template: "<div>hello</div>",
});

Sentry.addIntegration(Sentry.vueIntegration({ app }));
```
