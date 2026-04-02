# Performance Metrics


Learn how to attach performance metrics to your transactions.


Sentry's SDKs support sending performance metrics data to Sentry. These are numeric values attached to transactions that are aggregated and displayed in Sentry.

The React Native SDK automatically collects the following performance metrics:

- [ Cold and warm app start time ](/tracing/instrumentation/automatic-instrumentation/#app-start-instrumentation)
- [ Slow and frozen frame rendering ](/tracing/instrumentation/automatic-instrumentation/#slow-and-frozen-frames)

## Custom Measurements

In addition to automatic performance metrics, the SDK supports custom performance measurements on transactions. Sentry supports **custom performance measurements** on transactions: you define measurements that matter to your application (for example, memory usage, query time, or user action counts) and send them with the transaction from your SDK. They appear in **Dashboards**, **Discover**, and transaction trace detail. You can define up to 10 custom measurements per transaction; any additional ones are truncated. Configure and send them in your SDK; supported platforms:

- [Android (version `6.5.0` or later)](/platforms/android/performance/instrumentation/performance-metrics/)
- [Apple (version `7.28.0` or later)](/platforms/apple/performance/instrumentation/performance-metrics/)
- [Dart (version `6.11.0` or later)](/platforms/dart/performance/instrumentation/performance-metrics/)
- [Flutter (version `6.11.0` or later)](/platforms/dart/guides/flutter/performance/instrumentation/performance-metrics/)
- [Java (version `6.5.0` or later)](/platforms/java/performance/instrumentation/performance-metrics/)
- [JavaScript (version `7.0.0` or later)](/platforms/javascript/performance/instrumentation/performance-metrics/)
- [.NET (version `3.23.0` or later)](/platforms/dotnet/performance/instrumentation/performance-metrics/)
- [Python (version `1.5.12` or later)](/platforms/python/tracing/instrumentation/custom-instrumentation/)
- [React Native (version `4.0.0` or later)](/platforms/react-native/performance/instrumentation/performance-metrics/)
- [Ruby (version `5.8.0` or later)](/platforms/ruby/performance/instrumentation/performance-metrics/)
- [Rails (version `5.8.0` or later)](/platforms/ruby/guides/rails/performance/instrumentation/performance-metrics/)


To set a performance measurement, you need to supply the following:

- name (`string`)
- value (any numeric type - `float`, `integer`, etc.)
- unit (`string`, defaults to the string `none` if omitted)

Sentry supports adding arbitrary custom units, but we recommend using one of the [supported units listed below](./#supported-measurement-units).

```javascript
// Record amount of memory used
Sentry.setMeasurement("memoryUsed", 123, "byte");

// Record time when Footer component renders on page
Sentry.setMeasurement("ui.footerComponent.render", 1.3, "second");

// Record amount of times localStorage was read
Sentry.setMeasurement("localStorageRead", 4);
```

> **Note:** Currently, unit conversion is only supported once the data has already been stored. This means that, for example, `('myMeasurement', 60, 'second')` and `('myMeasurement', 3, 'minute')` would not be aggregated, but rather stored as two separate measurements. To avoid this, make sure to use a consistent unit when recording a custom measurement.


## Supported Measurement Units

Units augment measurement values by giving meaning to what otherwise might be abstract numbers. Adding units also allows Sentry to offer controls - unit conversions, filters, and so on - based on those units. For values that are unitless, you can supply an empty string or `none`.

### Duration Units

- `nanosecond`
- `microsecond`
- `millisecond`
- `second`
- `minute`
- `hour`
- `day`
- `week`

### Information Units

- `bit`
- `byte`
- `kilobyte`
- `kibibyte`
- `megabyte`
- `mebibyte`
- `gigabyte`
- `gibibyte`
- `terabyte`
- `tebibyte`
- `petabyte`
- `pebibyte`
- `exabyte`
- `exbibyte`

### Fraction Units

- `ratio`
- `percent`

If you want to explore further, you can find details about supported units in our [event ingestion documentation](https://getsentry.github.io/relay/relay_metrics/enum.MetricUnit.html).
