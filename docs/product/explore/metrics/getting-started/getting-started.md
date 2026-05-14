# Set Up


Learn how to set up Sentry's Application Metrics using our supported SDKs.


To set up Sentry's Application Metrics, use the links below for supported SDKs. After it's been set up, you'll be able to send counters, gauges, and distributions from your code and view them in Sentry with direct links to related traces.

## Supported SDKs

### JavaScript

- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 

### Java

- 
- 
- 

### Elixir

- 

### Mobile

- 
- 
- 
- 
- 
- 
- 
- 

### Python

- 
- 
- 
- 
- 
- 
- 
- 

### PHP

- 
- 
- 

### Ruby

- 

### Go

- 

### .NET

- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 

### Native

- 

### Gaming

- 
- 
- 

## Upcoming SDKs

We're actively working on adding Application Metrics support to additional SDKs:

- Rust

If you don't see your platform listed above, please reach out to us on [GitHub](https://github.com/getsentry/sentry/discussions/102275) or [Discord](https://discord.gg/sentry) and we'll get it prioritized.

## Best Practices

### Naming Conventions

Use descriptive, dot-separated names that indicate the metric's purpose:

- **Good**: `checkout.failed`, `email.sent`, `queue.depth`
- **Avoid**: `metric1`, `counter`, `x`

### Attributes

Add attributes to to query metrics like:

- `sum(api.request)` grouped by `endpoint`
- `sum(api.request)` where `status:500`
- `sum(api.request)` grouped by `region` where `method:POST`

### Units

Always specify units for clarity:

- Time: `millisecond`, `seconds`
- Size: `byte`, `kilobyte`, `megabyte`

### When to Instrument

Add metrics at key decision points in your code:

- **Before/after critical operations**: Track success and failure rates
- **At service boundaries**: Monitor external API calls, database queries
- **Business logic**: Capture important business events
- **Resource usage**: Track queue depths, connection pools, cache sizes
