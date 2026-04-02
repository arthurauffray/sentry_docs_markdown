# Blazor WebAssembly


Learn about Sentry's .NET integration with Blazor WebAssembly.


Sentry provides an integration with Blazor WebAssembly through the [Sentry.AspNetCore.Blazor.WebAssembly NuGet package](https://www.nuget.org/packages/Sentry.AspNetCore.Blazor.WebAssembly).

## Install


Add the Sentry dependency to your Blazor WebAssembly application:

```shell
dotnet add package Sentry.AspNetCore.Blazor.WebAssembly -v {{@inject packages.version('sentry.dotnet.aspnetcore.blazor.webassembly') }}
```

```powershell
Install-Package Sentry.AspNetCore.Blazor.WebAssembly -Version {{@inject packages.version('sentry.dotnet.aspnetcore.blazor.webassembly') }}
```

This package extends [Sentry.Extensions.Logging](/platforms/dotnet/guides/extensions-logging/). This means that in addition to the related Blazor WebAssembly features, you'll also get access to the `ILogger<T>` integration and other features available in the main [Sentry](/platforms/dotnet/) SDK through this package.

## Configure

Sentry integration with Blazor WebAssembly is done by calling `.UseSentry()` and specifying the options, for example:


```csharp
using Microsoft.AspNetCore.Components.WebAssembly.Hosting;
using Microsoft.Extensions.Logging;

var builder = WebAssemblyHostBuilder.CreateDefault(args);
builder.UseSentry(options =>
{
    options.Dsn = "YOUR_DSN_HERE";
    // When configuring for the first time, to see what the SDK is doing:
    options.Debug = true;
    // Adds request URL and headers, IP and name for users, etc.
    options.SendDefaultPii = true;
    // 
    options.TracesSampleRate = 0.1;
    // 
});

// Captures logError and higher as events
builder.Logging.AddSentry(o => o.InitializeSdk = false);

await builder.Build().RunAsync();
```

## Verify

This snippet includes an intentional error, so you can test that everything is working as soon as you set it up.

<!-- Platform-specific content: getting-started-verify -->


## Samples

- This [integration with Blazor WebAssembly](https://github.com/getsentry/sentry-dotnet/tree/main/samples/Sentry.Samples.AspNetCore.Blazor.Wasm) sample demonstrates using Sentry with Blazor WebAssembly. (**C#**)

## Next Steps

- Explore [practical guides](/guides/) on what to monitor, log, track, and investigate after setup
