# Godot Engine


Learn how to set up Sentry's Godot Engine SDK for error monitoring and performance tracking.


<!-- Platform-specific content: getting-started-primer -->


On this page, we get you up and running with Sentry's SDK.

Don't already have an account and Sentry project established? Head over to [sentry.io](https://sentry.io/signup/), then return to this page.

## Install

Sentry captures data through our addon for Godot Engine which you can install in your project.

<!-- Platform-specific content: getting-started-install -->


## Configure

<!-- Platform-specific content: getting-started-config -->


## Verify

Add a `Node` to your test scene and attach a script with the following content:

<!-- Platform-specific content: getting-started-verify -->


This snippet includes message capturing, so you can test that everything is working as soon as you set it up.

> **Note:** Learn more about manually capturing an error or message in our [Usage documentation](/usage/).

To view and resolve the recorded error, log into [sentry.io](https://sentry.io) and select your project. Clicking on the error's title will open a page where you can see detailed information and mark it as resolved.

## Next Steps

- Explore [practical guides](/guides/) on what to monitor, log, track, and investigate after setup
