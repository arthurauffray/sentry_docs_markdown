# Cloudflare Durable Objects


Learn how to add Sentry instrumentation for Cloudflare Durable Objects.


_Available since version 9.16.0._

You can use the `instrumentDurableObjectWithSentry` method to instrument [Cloudflare Durable Objects](https://developers.cloudflare.com/durable-objects/).

```typescript

class MyDurableObjectBase extends DurableObject {
  // impl
}

// Export your named class as defined in your wrangler config
export const MyDurableObject = Sentry.instrumentDurableObjectWithSentry(
  (env: Env) => ({
    dsn: "YOUR_DSN_HERE",
    tracesSampleRate: 1.0,
  }),
  MyDurableObjectBase
);
```

## RPC Trace Propagation

To enable distributed tracing across RPC calls to your Durable Objects, see [Distributed Tracing](/tracing/distributed-tracing).
