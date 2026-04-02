# PowerShell


Learn how to set up Sentry's PowerShell SDK for error monitoring and performance tracking.


<!-- Platform-specific content: getting-started-primer -->


On this page, we get you up and running with Sentry's PowerShell SDK. The PowerShell Sentry SDK is tested to work with:

- PowerShell 7.4+ on Windows, macOS, and Linux
- Windows PowerShell 5.1

The PowerShell SDK is based on the Sentry .NET SDK. You can refer to the [.NET SDK docs](/platforms/dotnet/configuration) for the documentation of advanced features you don't find here.

## Install

Sentry captures data by using an SDK within your application’s runtime.

<!-- Platform-specific content: getting-started-install -->


## Configure

Configuration should happen as early as possible in your application's lifecycle.

<!-- Platform-specific content: getting-started-config -->


## Verify

This snippet includes an intentional error, so you can test that everything is working as soon as you set it up.

<!-- Platform-specific content: getting-started-verify -->


> **Note:** Learn more about manually capturing an error or message in our [Usage documentation](/usage/).

To view and resolve the recorded error, log into [sentry.io](https://sentry.io) and select your project. Clicking on the error's title will open a page where you can see detailed information and mark it as resolved.
