# LaunchDarkly


Learn how to use Sentry with LaunchDarkly.


The [LaunchDarkly](https://launchdarkly.com/) integration tracks feature flag evaluations produced by the LaunchDarkly SDK. These evaluations are held in memory and are sent to Sentry on error and transaction events. **At the moment, we only support boolean flag evaluations.**

## Install

Install `sentry-sdk` from PyPI:

```bash
pip install sentry-sdk
```
```bash
uv add sentry-sdk
```

## Configure

Add `LaunchDarklyIntegration()` to your `integrations` list:

```python
import sentry_sdk
from sentry_sdk.integrations.launchdarkly import LaunchDarklyIntegration

sentry_sdk.init(
    dsn="YOUR_DSN_HERE",
    # Add data like request headers and IP for users, if applicable;
    # see https://docs.sentry.io/platforms/python/data-management/data-collected/ for more info
    send_default_pii=True,
    integrations=[
        LaunchDarklyIntegration(),
    ],
)
```

## Verify

The integration is tested by evaluating a feature flag using your LaunchDarkly SDK before capturing an exception.

```python
import ldclient
import sentry_sdk

client = ldclient.get()
client.variation("hello", Context.create("test-context"), False)

sentry_sdk.capture_exception(Exception("Something went wrong!"))
```

Visit the Sentry website and confirm that your error event has recorded the feature flag "hello" and its value "false".

## Supported Versions

- launchdarkly-server-sdk >= 9.8.0
- sentry-sdk >= 2.19.2
- python >= 3.8

<!-- Platform-specific content: feature-flags/next-steps -->
