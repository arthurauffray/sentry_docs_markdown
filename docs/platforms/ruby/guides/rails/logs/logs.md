# Set Up Logs


Structured logs allow you to send, view and query logs sent from your Rails applications within Sentry.


With Sentry Structured Logs, you can send text-based log information from your Rails applications to Sentry. Once in Sentry, these logs can be viewed alongside relevant errors, searched by text-string, or searched using their individual attributes.

## Requirements

<!-- Platform-specific content: logs/requirements -->


## Setup

<!-- Platform-specific content: logs/setup -->


## Usage

<!-- Platform-specific content: logs/usage -->


## Options

<!-- Platform-specific content: logs/options -->


## Best Practices

<!-- Platform-specific content: logs/best-practices -->


## Default Attributes

<!-- Platform-specific content: logs/default-attributes -->


## Troubleshooting

If logs aren't appearing in Sentry:

**Verify configuration:**
```ruby
Sentry.init do |config|
  config.enable_logs = true  # Must be set
end
```

**Test your setup:**

```ruby
Sentry.logger.info("Test log message")
Sentry.get_current_client.flush
```

Then verify if the log appears in Sentry.

**Enable debug mode:**
```ruby
config.debug = true  # See SDK diagnostic output
```
