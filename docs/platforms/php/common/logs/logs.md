# Set Up Logs


Structured logs allow you to send, view and query logs sent from your applications within Sentry.


With Sentry Structured Logs, you can send text-based log information from your applications to Sentry. Once in Sentry, these logs can be viewed alongside relevant errors, searched by text-string, or searched using their individual attributes.

## Requirements

<!-- Platform-specific content: logs/requirements -->


## Setup

<!-- Platform-specific content: logs/setup -->


## Usage

<!-- Platform-specific content: logs/usage -->


## Automatic Log Flushing

Logs are usually flushed at the end of a request or job. If a single request or job can produce a lot of log lines, set `log_flush_threshold` to flush automatically once the buffer reaches the configured size.

```php
\Sentry\init([
    'dsn' => 'YOUR_DSN_HERE',
    'enable_logs' => true,
    'log_flush_threshold' => 5,
]);
```

We don't recommend flushing too often, because each flush sends a network request and can add latency. If you expect frequent flushes for a request or job, a local [Relay](/product/relay/getting-started/) can help reduce that added latency.

## Options

<!-- Platform-specific content: logs/options -->


## Best Practices

<!-- Platform-specific content: logs/best-practices -->


## Default Attributes

<!-- Platform-specific content: logs/default-attributes -->


## Other Logging Integrations

<!-- Platform-specific content: logs/integrations -->
