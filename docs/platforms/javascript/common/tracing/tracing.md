# Set Up Tracing


Learn how to enable tracing in your app.


With [tracing](/product/dashboards/sentry-dashboards/), Sentry automatically tracks your software performance across your application services, measuring metrics like throughput and latency, and displaying the impact of errors across multiple systems.


  > **Note:** If you’re adopting Tracing in a high-throughput environment, we recommend testing prior to deployment to ensure that your service’s performance characteristics maintain expectations.

  
    > **Note:** Sentry can integrate with <strong>OpenTelemetry</strong>. You can find more
>       information about it
>       [here](/opentelemetry/).
  


## Enable Tracing

<!-- Platform-specific content: performance/enable-tracing -->


## Configure


  Enable tracing by configuring the sampling rate for traces. Set the sample
  rate as follows:


  Enable tracing by setting the sample rate for your traces.


<!-- Platform-specific content: performance/configure-sample-rate -->


- You can establish a uniform sample rate for all transactions by setting the `traces-sample-rate` option in your SDK config to a number between `0` and `1`. (For example, to send 20% of transactions, set `traces-sample-rate` to `0.2`.)
- For more granular control over sampling, you can set the sample rate based on the transaction itself and the context in which it's captured, by providing a function to the `traces-sampler` config option.

The two options are mutually exclusive. If both are set, `traces-sampler` will take precedence.

You can find more in-depth explanations and examples about sampling configuration in [Configure Sampling](./configure-sampling).

## Distributed Tracing

Sentry captures distributed traces consisting of transactions and spans, which measure individual services and individual operations within those services, respectively. Learn more about our model in [Distributed Tracing](/product/sentry-basics/tracing/distributed-tracing/).

## Verify


Verify that tracing is working correctly by using our [automatic instrumentation](/tracing/instrumentation/automatic-instrumentation/) or by starting and finishing a transaction using [custom instrumentation](/tracing/instrumentation/custom-instrumentation/).


While you're testing, set `traces-sample-rate` to `1.0`, as that ensures that every transaction will be sent to Sentry. Once testing is complete, you may want to set a lower `traces-sample-rate` value, or switch to using `traces-sampler` to selectively sample and filter your transactions, based on contextual data.

If you leave your sample rate at `1.0`, a transaction will be sent every time a user loads a page or navigates within your app. Depending on the amount of traffic your application gets, this may mean a lot of transactions. If you have a high-load, backend application, you may want to consider setting a lower `traces-sample-rate` value, or switching to using `traces-sampler` to selectively sample and filter your transactions, based on contextual data.


  ## Automatic Instrumentation

See [Automatic Instrumentation](/tracing/instrumentation/automatic-instrumentation) to learn about all the things that the SDK automatically instruments for you.


## Custom Instrumentation

You can also manually start spans to instrument specific parts of your code. This is useful when you want to measure the performance of a specific operation or function.

- [Tracing APIs](/apis/#tracing): Find
  information about APIs for custom tracing instrumentation
- [Instrumentation](/tracing/instrumentation/):
  Find information about manual instrumentation with the Sentry SDK
- [Sending Span Metrics](/tracing/span-metrics/):
  Learn how to capture metrics on your spans


## Replay Linking

When [Session Replay](/product/explore/session-replay/) is enabled, traces appear in the Replay timeline. This lets you correlate performance data with exactly what the user was seeing and doing.

From any trace, click the replay link to jump directly to the replay and see the user's experience during that operation. From a replay, click any trace span in the timeline to drill into performance details.

This bidirectional linking helps you understand not just *how long* something took, but *what impact* it had on the user's experience.


## Disabling Tracing

If you want to disable tracing, you _should not_ set `tracesSampleRate` at
all. Setting it to `0` will not disable tracing, it will simply never send any
traces to Sentry.
Instead, neither `tracesSampleRate` nor `tracesSampler` should be defined in your SDK config to fully disable tracing.


  In addition, you can set `__SENTRY_TRACING__` to `false` to ensure the tracing code
  is removed from your production build. This will result in{" "}
  [trace propagation](/tracing/distributed-tracing/){" "}
  being disabled as well. See{" "}
  [Tree Shaking](/configuration/tree-shaking/){" "}
  for more information.


## Related Features

- [Session Replay](/session-replay/) — Traces appear in the Replay timeline, showing performance data alongside the user's actions.
- [Logs](/logs/) — Logs emitted during a trace are automatically linked, giving you diagnostic context for each operation.

## Tracing Next Steps
