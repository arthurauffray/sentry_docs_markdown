# Monolog


Learn how to use Monolog with Sentry's Symfony SDK.


Monolog logs can be captured as [Sentry Logs](/logs/) for better searchability and querying.

To enable this, set `enable_logs` to `true` in your Sentry configuration:

```yaml
sentry:
  options:
    enable_logs: true
```

Then configure the Monolog handler for logs:

```yaml
services:
  Sentry\SentryBundle\Monolog\LogsHandler:
    arguments:
      - !php/const Monolog\Logger::WARNING

monolog:
  handlers:
    sentry_logs:
      type: service
      id: Sentry\SentryBundle\Monolog\LogsHandler
```

You can control which log levels are sent to Sentry Logs by configuring the handler's minimum level in your services configuration.

## Breadcrumbs

When using [Monolog](https://github.com/Seldaek/monolog) you can configure a [breadcrumb](../../enriching-events/breadcrumbs/) handler to capture Monolog messages as breadcrumbs.
The breadcrumb handler does not send anything to Sentry directly. It records breadcrumbs that are attached to a later event or exception.

```yaml
services:
  Sentry\Monolog\BreadcrumbHandler:
    arguments:
      $hub: '@Sentry\State\HubInterface'
      $level: !php/const Monolog\Logger::INFO
```

```yaml
monolog:
  handlers:
    sentry_breadcrumbs:
      type: service
      name: sentry_breadcrumbs
      id: Sentry\Monolog\BreadcrumbHandler
```
