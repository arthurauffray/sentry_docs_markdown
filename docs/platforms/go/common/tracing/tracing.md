# Set Up Tracing


Learn how to enable tracing in your app and discover valuable performance insights of your application.


With [tracing](/product/dashboards/sentry-dashboards/), Sentry tracks your software performance, measuring metrics like throughput and latency, and displaying the impact of errors across multiple systems. Sentry captures distributed traces consisting of transactions and spans, which measure individual services and individual operations within those services. Learn more about our model in [Distributed Tracing](/product/sentry-basics/tracing/distributed-tracing/).

> **Note:** If you’re adopting Tracing in a high-throughput environment, we recommend testing prior to deployment to ensure that your service’s performance characteristics maintain expectations.

> **Note:** Sentry can integrate with <strong>OpenTelemetry</strong>. You can find more
>   information about it
>   [here](/tracing/instrumentation/opentelemetry/).


## Requirements
- Tracing is available for the Sentry's Go SDK version ≥ 0.9.0.

## Configure

First, enable tracing and configure the sample rate for transactions. Set the sample rate for your transactions by either:

- Setting a uniform sample rate for all transactions using the `traces-sample-rate` option in your SDK config to a number between `0` and `1`. (For example, to send 20% of transactions, set `traces-sample-rate` to `0.2`.)
- Controlling the sample rate based on the transaction itself and the context in which it's captured, by providing a function to the `traces-sampler` config option.

The two options are meant to be mutually exclusive. If you set both, `traces-sampler` will take precedence.

<!-- Platform-specific content: performance/configure-sample-rate -->


Learn more about tracing [options](/configuration/options/#tracing-options), how to use the [TracesSampler](/configuration/sampling/#setting-a-sampling-function) function, or how to [sample transactions](/configuration/sampling/#sampling-transaction-events).

## Verify

If you're using an HTTP framework with Sentry middleware (Gin, Echo, Fiber, etc.), transactions are created automatically for every incoming request. See [Automatic Instrumentation](/tracing/instrumentation/auto-instrumentation/) for details.

If you're not using a supported framework, you can manually create transactions. Learn how in our [Custom Instrumentation](/tracing/instrumentation/custom-instrumentation/) content.

While you're testing, set `traces-sample-rate` to `1.0`, as that ensures that every transaction will be sent to Sentry. Once testing is complete, you may want to set a lower `traces-sample-rate` value, or switch to using `traces-sampler` to selectively sample and filter your transactions, based on contextual data.

## Next Steps
