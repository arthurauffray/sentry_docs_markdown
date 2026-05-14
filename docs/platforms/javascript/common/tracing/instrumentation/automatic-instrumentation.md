# Automatic Instrumentation


Learn what spans are captured after tracing is enabled.


> **Note:** Capturing spans requires that you first [set up tracing in your app](/tracing/) if you haven't already.

<!-- Platform-specific content: performance/automatic-instrumentation-intro -->


## What's Captured Automatically

Once you enable tracing, the SDK automatically captures performance data without additional code:

| What | Description | Metrics |
|------|-------------|---------|
| **Page loads** | Full page load performance | LCP, CLS, TTFB |
| **Navigations** | Client-side route changes | Duration, Web Vitals |
| **HTTP requests** | All fetch/XHR calls | Duration, status, URL |
| **User interactions** | Clicks, inputs that trigger work | INP (responsiveness) |
| **Long tasks** | Main thread blocking > 50ms | Duration, attribution |

<!-- Platform-specific content: performance/what-instrumentation-provides -->


## Enable Instrumentation

<!-- Platform-specific content: performance/enable-automatic-instrumentation -->


## Disable Automatic Instrumentation

For Astro version `3.5.2` and up, you can optionally disable the automatic server instrumentation by turning off the `requestHandler` auto instrumentation option:

```javascript


export default defineConfig({
  integrations: [
    sentry({
      autoInstrumentation: {
        requestHandler: false,
      },
    }),
  ],
  output: "server",
});
```


## Common Configuration

Most apps only need these options:

- [Distributed Tracing Targets](#distributed-tracing-targets) — Connect frontend and backend spans
- [Customize Span Names](#customize-span-names) — Normalize URLs or add context
- [Filter Out Unwanted Requests](#filter-out-unwanted-requests) — Exclude health checks, analytics

### Distributed Tracing Targets

' defaultValue={'[\'localhost\', /^\\\/$/]'}>

Controls which outgoing requests include tracing headers (`sentry-trace` and `baggage`). **Required for connecting frontend spans to backend spans.**

By default, tracing headers are only attached to requests containing `localhost` or starting with `/`. Add your API domains to trace requests across services:

<!-- Platform-specific content: performance/tracePropagationTargets-example -->


> **Warning:** Your server must allow these headers via CORS: `Access-Control-Allow-Headers: sentry-trace, baggage`


### Customize Span Names

 StartSpanOptions'>

Modify span data before it's captured. Useful for adding context or normalizing URLs with dynamic segments:

<!-- Platform-specific content: performance/beforeNavigate-example -->


> **Note:** For React Router integration, see [React Router Integration](/configuration/integrations/react-router/) for automatic route-based span names.


### Filter Out Unwanted Requests

 boolean'>

Exclude requests from tracing, such as health checks or analytics pings:

<!-- Platform-specific content: performance/filter-span-example -->


## Web Vitals & Interactions

### Interaction to Next Paint (INP)


Automatically captures [INP](/product/dashboards/sentry-dashboards/frontend/web-vitals/web-vitals-concepts/#interaction-to-next-paint-inp) events to measure responsiveness. Results appear in the [Web Vitals](/product/dashboards/sentry-dashboards/frontend/web-vitals/) module.

Default: `true` in SDK 8.x+, `false` in 7.x.

> **INP replaces FID:** As of SDK version 10.0.0, First Input Delay (FID) is no longer reported. Google deprecated FID in favor of INP, which provides a more comprehensive measure of responsiveness. If you have alerts or dashboards based on FID, update them to use INP instead.

<!-- Platform-specific content: performance/enable-inp-example -->


Sample rate for INP spans, applied on top of `tracesSampleRate`. For example, `interactionsSampleRate: 0.5` with `tracesSampleRate: 0.1` results in 5% of interactions captured.


## Advanced Options

**Timing & Timeout Options**


Time in ms to wait before finishing a pageload/navigation span when no unfinished child spans remain.


Maximum duration in ms for pageload/navigation spans. Spans exceeding this are automatically finished.


Maximum time in ms a child span can run before the parent pageload/navigation span is finished.


**Enable/Disable Specific Instrumentation**


Enable/disable automatic `pageload` span creation on initial page load.


Enable/disable automatic `navigation` span creation on history changes.


Enable/disable automatic spans for long tasks (main thread blocking > 50ms).


Enable/disable spans for long animation frames. Falls back to long tasks if browser doesn't support long animation frames.


Mark pageload/navigation spans as "cancelled" when the tab moves to background. Recommended to keep enabled for accurate measurements.


Enable the [`Sentry.reportPageLoaded()` function](/apis/#reportPageLoaded).


Enable/disable automatic span creation for `fetch` requests.


Enable/disable automatic span creation for `XMLHttpRequest` (XHR) requests.


Enable/disable adding detailed HTTP timing data (DNS lookup, TLS handshake, etc.) to fetch/XHR spans via the Performance Resource Timing API.


Controls how new pageload spans are linked to the previous trace. Set to `'in-memory'` to link within the same page lifecycle, `'session-storage'` to persist links across page reloads via session storage, or `false` to disable trace linking.


**Filtering & Ignoring Spans**

' defaultValue='[]' availableSince='9.23.0'>

Ignore specific resource span categories by their `op` (e.g., `resource.script`, `resource.css`):

```javascript
Sentry.init({
  integrations: [
    Sentry.browserTracingIntegration({
      ignoreResourceSpans: ['resource.css', 'resource.script'],
    }),
  ],
});
```


' defaultValue='[]' availableSince='9.23.0'>

Ignore spans created from `performance.mark()` and `performance.measure()`:

```javascript
Sentry.init({
  integrations: [
    Sentry.browserTracingIntegration({
      ignorePerformanceApiSpans: ['myMeasurement', /myMark/],
    }),
  ],
});
```


Callback invoked when a span starts for an outgoing fetch/XHR request. Use to annotate spans with additional attributes based on request headers.


## Next.js Configuration

The `browserTracingIntegration` is automatically enabled in `@sentry/nextjs`. To customize options, include it explicitly in `instrumentation-client.js`:

```javascript

Sentry.init({
  dsn: "YOUR_DSN_HERE",
  integrations: [
    Sentry.browserTracingIntegration({
      // your options here
    }),
  ],
  tracesSampleRate: 1.0,
  tracePropagationTargets: ["localhost", /^\//,  /^https:\/\/yourserver\.io\/api/],
});
```
