# GoogleCloudGrpc


Google Cloud Platform service requests tracking for GRPC APIs. (default)


_Import name: `Sentry.googleCloudGrpcIntegration`_

This integration is enabled by default. If you'd like to modify your default integrations, read [this](./../#modifying-default-integrations).

Adds instrumentation for GRPC APIs on Google Cloud to automatically create spans.

```JavaScript
Sentry.init({
  integrations: [Sentry.googleCloudGrpcIntegration()],
});
```
