# Set Up Logs


Structured logs allow you to send, view and query logs sent from your Symfony applications within Sentry.


With Sentry Structured Logs, you can send text-based log information from your Symfony applications to Sentry. Once in Sentry, these logs can be viewed alongside relevant errors, searched by text-string, or searched using their individual attributes.

## Requirements

<!-- Platform-specific content: logs/requirements -->


## Setup

<!-- Platform-specific content: logs/setup -->


## Usage

<!-- Platform-specific content: logs/usage -->


## Automatic Log Flushing

Symfony already flushes the Sentry log handler when a request or command finishes. If a single request or command can produce a high volume of logs, set `log_flush_threshold` to send partial log batches before it completes.

```yaml
sentry:
  options:
    enable_logs: true
    log_flush_threshold: 5
```

We don't recommend flushing too often, because each flush sends a network request and can add latency. If you expect frequent flushes for a request or command, a local [Relay](/product/relay/getting-started/) can help reduce that added latency.

## Options

<!-- Platform-specific content: logs/options -->


## Default Attributes

<!-- Platform-specific content: logs/default-attributes -->


## Other Logging Integrations

<!-- Platform-specific content: logs/integrations -->
