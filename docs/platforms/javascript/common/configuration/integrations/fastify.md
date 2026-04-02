# Fastify


Adds performance instrumentation for Fastify. (default)


For more information on setting up Sentry Fastify support, see the [Fastify Sentry documentation](/platforms/javascript/guides/fastify/).

> **Note:** This integration only works in the Node.js and Bun runtimes.

_Import name: `Sentry.fastifyIntegration`_

This integration is enabled by default when performance monitoring is enabled. If you'd like to modify your default integrations, read [this](./../#modifying-default-integrations).

The `fastifyIntegration` adds instrumentation for the Fastify framework to capture spans using [`@opentelemetry/instrumentation-fastify`](https://www.npmjs.com/package/@opentelemetry/instrumentation-fastify).

```JavaScript
Sentry.init({
  integrations: [Sentry.fastifyIntegration()],
});
```

## Supported Versions

- `fastify`: `^3.0.0 || ^4.0.0`
