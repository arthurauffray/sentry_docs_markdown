# Sentry with OTel


Learn how to link Sentry SDK traces with OpenTelemetry instrumented services.


If you're using both Sentry SDKs and OpenTelemetry instrumentation, you can link them together for end-to-end [distributed tracing](/concepts/key-terms/tracing/distributed-tracing/).

## Linking Sentry and OTLP Traces

If you have a Sentry SDK on your frontend or mobile app making requests to an OTLP-instrumented backend, enable `propagateTraceparent` in your SDK initialization to link them into a single distributed trace. This sends the W3C `traceparent` header with outgoing requests, which your OTLP-instrumented backend will pick up and continue.

This gives you end-to-end visibility:

<!-- Image: Sentry Distributed Trace -->

The following SDKs support the `propagateTraceparent` option:

<div style={{display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: '1.5rem'}}>

  <div>

  ### JavaScript

  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 

  </div>
  <div>

  ### &nbsp;

  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 

  </div>
  <div>

  ### Mobile

  - 
  - 
  - 
  - 

  </div>
</div>

## OTLP Integration

If you're running both a Sentry SDK and OTel instrumentation in the same backend service, use the OTLP Integration. This forces Sentry and OTel to share the same trace ID internally, so errors captured by Sentry are automatically linked to your OTLP traces.

- 
- 
- 
Coming Soon:
- 
-
