# Solid Error Boundary


Learn how to wrap Solid error boundaries to automatically capture errors.


The Sentry SDK exports a function to wrap the native Solid error boundary component to automatically capture exceptions
from inside a component tree and render a fallback component.

Wrap the native Solid `ErrorBoundary` component with `Sentry.withSentryErrorBoundary`.

<!-- Platform-specific content: getting-started-capture-errors -->
