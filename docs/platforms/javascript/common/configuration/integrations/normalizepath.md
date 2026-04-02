# NormalizePath


Normalises paths to the app root directory. (default)


> **Note:** This integration only works in the Deno runtime.

_Import name: `Sentry.normalizePathsIntegration`_

This integration is enabled by default. If you'd like to modify your default integrations, read [this](./../#modifying-default-integrations).

Normalises paths to the app root directory so that error stack frames can be processed by Sentry.

```JavaScript
Sentry.init({
  integrations: [Sentry.normalizePathsIntegration()],
});
```
