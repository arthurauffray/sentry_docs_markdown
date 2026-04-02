# Nest.js


Adds performance instrumentation for Nest.js. (default)


For more information on setting up Sentry Nest.js support, see the [Nest.js Sentry documentation](/platforms/javascript/guides/nestjs/).

> **Note:** This integration only works in the Node.js and Bun runtimes.

_Import name: `Sentry.nestIntegration`_

This integration is enabled by default when performance monitoring is enabled. If you'd like to modify your default integrations, read [this](./../#modifying-default-integrations).

The `nestIntegration` adds instrumentation for the Nest.js framework to capture spans using [`@opentelemetry/instrumentation-nestjs-core`](https://www.npmjs.com/package/@opentelemetry/instrumentation-nestjs-core).

```JavaScript
Sentry.init({
  integrations: [Sentry.nestIntegration()],
});
```

## Supported Versions

- Nest.js `>=4.0.0`
