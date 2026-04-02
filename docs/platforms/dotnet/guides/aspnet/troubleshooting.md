# Troubleshooting


Learn more about how to troubleshoot common issues with the ASP.NET SDK.


## Configuration Issues

### Proxy Server

Often, your server can only access the internet through a proxy server.
If that's the case, make sure your proxy server is listed in the `web.config` so the `HttpClient`
used by Sentry's SDK can pick it up.

```xml
<system.net>
    <defaultProxy>

    </defaultProxy>
</system.net>
```

### TLS 1.2 Support & Windows Server

If you're not able to capture events from ASP.NET to Sentry
on older versions of Windows Server, with the older .NET Framework, you must enable TLS 1.2.

```
using System.Net;

ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls12
```

### SentrSdk.Init With Error

If you get the following error during Sentry initialization, you may have a misconfiguration on your Web.config:

`System.IO.FileNotFoundException: Could not load file or assembly System.Net.Http, Version=4.0.0.0`

You can fix it with one of the three solutions below:

- Find the `assemblyIdentity` for `System.Net.Http` and remove the `bindingRedirect`.

```xml
<dependentAssembly>

</dependentAssembly>
```

- Find the `assemblyIdentity` for `System.Net.Http` and lower the newVersion to `4.0.0.0`.

```xml
<dependentAssembly>


</dependentAssembly>
```

- Install the latest package from `System.Net.Http` in NuGet into your project.

You can find more information about the problem [in this GitHub issue](https://github.com/dotnet/runtime/issues/24382).

### Tags Not Showing if Set on Application_Start

This happens because the `scope` from `requests` will be different from the one executed during the execution of Application_Start.
To apply `Tags` globally, it's recommended that you set them in `SentryOptions`, as shown in the example below:


```csharp
SentrySdk.Init(options =>
{
  options.Dsn = "YOUR_DSN_HERE";
  options.SendDefaultPii = true;
  options.DefaultTags.Add("TagName", "value");
});
```

<!-- Platform-specific content: troubleshooting -->
