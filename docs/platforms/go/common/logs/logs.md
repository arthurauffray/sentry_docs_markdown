# Set Up Logs in Go


Structured logs allow you to send, view, and query logs sent from your applications within Sentry.


With Sentry Structured Logs, you can send text-based log information from your applications to Sentry. Once in Sentry, these logs can be viewed alongside relevant errors, searched by text-string, or searched using their individual attributes.

## Requirements

<!-- Platform-specific content: logs/requirements -->


## Setup

<!-- Platform-specific content: logs/setup -->


## Usage

<!-- Platform-specific content: logs/usage -->


## Options

<!-- Platform-specific content: logs/options -->


### Debug

If the `Debug` init option is set to true, calls to the `sentry.Logger` will also print to the console with the appropriate log level.

## Correlating Logs With Traces

In order to properly attach the correct trace with each log entry, a `context.Context` is required.
If you're using logs combined with tracing, you should pass the correct context to properly attach each trace with the appropriate logs.

## Best Practices

<!-- Platform-specific content: logs/best-practices -->


## Default Attributes

<!-- Platform-specific content: logs/default-attributes -->


## Other Logging Integrations

<!-- Platform-specific content: logs/integrations -->
