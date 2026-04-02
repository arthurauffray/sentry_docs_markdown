# OpenTelemetry Setup


Setting up Sentry with OpenTelemetry.


There are multiple ways to configure our OpenTelemetry integration. You may chose between using our Java Agent or using one of our agentless dependencies.

## Java Agent

<!-- Platform-specific content: performance/opentelemetry-setup/agent-explanation -->


For a guide on how to set up `sentry-opentelemetry-agent`, please have a look at [the detailed Agent docs](/opentelemetry/setup/agent).

## Agentless

<!-- Platform-specific content: performance/opentelemetry-setup/agentless-explanation -->


For a guide on how to set up agentless, please have a look at [the detailed Agentless docs](/opentelemetry/setup/agentless).

## OTLP

If you want OpenTelemetry to handle tracing and export spans via OTLP directly to Sentry, while Sentry handles errors, logs, and metrics, you can use the `sentry-opentelemetry-otlp` module. This is a lightweight integration where Sentry only reads the trace and span IDs from the OpenTelemetry `Context` to correlate its events with OpenTelemetry traces. Unlike the Agent and Agentless integrations above, it does not use OpenTelemetry for scope storage or span creation within the Sentry SDK.

For a guide on how to set up OTLP, please have a look at [the detailed OTLP docs](/opentelemetry/setup/otlp).
