# Set Up Logs


Structured logs allow you to send, view and query logs sent from your Laravel applications within Sentry.


With Sentry Structured Logs, you can send text-based log information from your Laravel applications to Sentry. Once in Sentry, these logs can be viewed alongside relevant errors, searched by text-string, or searched using their individual attributes.

## Requirements

<!-- Platform-specific content: logs/requirements -->


## Setup

<!-- Platform-specific content: logs/setup -->


## Usage

<!-- Platform-specific content: logs/usage -->


## Automatic Log Flushing

Laravel already flushes the Sentry log handler when a request, command, or job finishes. If a single request, command, or job can produce a high volume of logs, set `SENTRY_LOG_FLUSH_THRESHOLD` to send partial log batches before it completes.

```bash
SENTRY_ENABLE_LOGS=true
SENTRY_LOG_FLUSH_THRESHOLD=5
```

We don't recommend flushing too often, because each flush sends a network request and can add latency. If you expect frequent flushes for a request, command, or job, a local [Relay](/product/relay/getting-started/) can help reduce that added latency.

## Options

<!-- Platform-specific content: logs/options -->


## Best Practices

<!-- Platform-specific content: logs/best-practices -->


## Default Attributes

<!-- Platform-specific content: logs/default-attributes -->


## Troubleshooting

If your logs are not appearing in Sentry, check or test the following:

If you are testing in Tinker (`php artisan tinker`), make sure to call `\Sentry\logger()->flush();` manually to send Logs to Sentry as it does not trigger automatically.

Check your `config/logging.php` and ensure the default log channel and stack channel allow configuration using environment variables:

```php
    // ...
    'default' => env('LOG_CHANNEL', 'stack'),
    // ...
    'channels' => [
        'stack' => [
            'driver' => 'stack',
            'channels' => explode(',', (string) env('LOG_STACK', 'single')),
            'ignore_exceptions' => false,
        ],
    // ...
```

Ensure that if you have defined the `LOG_LEVEL` in your `.env` file, it is set to a level that allows the logs you are expecting to be sent to Sentry.

To test your setup regardless of the Laravel configuration, you can send a test log message to Sentry with the following snippet:

```php
\Sentry\logger()->info('A test log message');
\Sentry\logger()->flush();
```

If that does not work, check your DSN configuration using `php artisan sentry:test`.
