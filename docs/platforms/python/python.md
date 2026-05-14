# Python


Sentry's Python SDK enables automatic reporting of errors and performance data in your application.


## Prerequisites

- You need a Sentry [account](https://sentry.io/signup/) and [project](/product/projects/)
- Read one of our dedicated guides if you use any of the [frameworks](/integrations/#web-frameworks) we support

## Install

Install the Sentry SDK using [`pip`](https://pip.pypa.io/en/stable/):

```bash
pip install "sentry-sdk"
```

```bash
uv add "sentry-sdk"
```

## Configure

Choose the features you want to configure, and this guide will show you how:


Configuration should happen as **early as possible** in your application's lifecycle.

```python
import sentry_sdk

sentry_sdk.init(
    dsn="YOUR_DSN_HERE",
    # Add request headers and IP for users,
    # see https://docs.sentry.io/platforms/python/data-management/data-collected/ for more info
    send_default_pii=True,
# Set traces_sample_rate to 1.0 to capture 100%
    # of transactions for tracing.
    traces_sample_rate=1.0,

# To collect profiles for all profile sessions,
    # set `profile_session_sample_rate` to 1.0.
    profile_session_sample_rate=1.0,
    # Profiles will be automatically collected while
    # there is an active span.
    profile_lifecycle="trace",

# Enable logs to be sent to Sentry
    enable_logs=True,
)
```

In async programs, it's recommended to call `sentry_sdk.init()` inside an `async` function to ensure async code is instrumented properly. If possible, we recommend calling `sentry_sdk.init()` at the beginning of the first `async` function you call.

```python
import asyncio
import sentry_sdk

async def main():
    sentry_sdk.init(
        ...  # same as above
    )

asyncio.run(main())
```

## Verify

Add this intentional error to your application to test that everything is working right away.

```py
division_by_zero = 1 / 0
```

> **Note:** Learn more about manually capturing an error or message in our [Usage documentation](/usage/).

To view and resolve the recorded error, log into [sentry.io](https://sentry.io) and select your project. Clicking on the error's title will open a page where you can see detailed information and mark it as resolved.

> **Note:** Not seeing your error in Sentry? Make sure you're running the above example from a file and not from a Python shell like IPython.

## Next Steps

- Explore [practical guides](/guides/) on what to monitor, log, track, and investigate after setup
- Dive straight into the API with our [API docs](https://getsentry.github.io/sentry-python/)
