# Game Consoles


Learn how to configure your Unity SDK to capture errors on Xbox, PlayStation and Nintendo Switch.


## How It Works

The Unity SDK is a hybrid integration built on top of the [.NET SDK](/platforms/dotnet/). The C# layer captures managed exceptions and enriches events with context, while platform-specific native SDKs capture native crashes. Both layers synchronize scope data bidirectionally.

On console platforms, the Unity SDK and console SDK work together:

- The **C# layer** captures managed exceptions and adds context (breadcrumbs, tags, user data)
- The **console layer** captures native crashes via platform-specific mechanisms
- Scope data syncs between layers so native crashes include your C# context

Each console has a different crash capture model:

| Platform            | How crashes are captured                                 |
| ------------------- | -------------------------------------------------------- |
| **Xbox**            | SDK integration via Microsoft's GDK (similar to Windows) |
| **PlayStation**     | Crash reports flow through Sony's servers to Sentry      |
| **Nintendo Switch** | Nintendo's crash reporting forwards directly to Sentry   |

## Getting Started

Sentry supports [PlayStation](/platforms/playstation/), [Xbox](/platforms/xbox/) and [Nintendo Switch](/platforms/nintendo-switch/) via the Unity SDK. Once you submit the middleware verification process, we'll reach out and send you an invite to our private GitHub repositories with console-specific code.
This allows your configuration and custom data set via C# to show up in C# exceptions as well as crash dumps on these console platforms.

> **Note:** Access to Sentry's error and crash reporting for consoles is a paid feature.
>   We will review the pricing and details with you during the verification
>   process.

## Nintendo Switch

You can get started using Sentry on Nintendo Switch without any changes to your game, on devkits as well as retail devices.

It can be done directly on Nintendo's CRPORTAL. The two environments available are [lp1 for retail devices](https://crash-report.wc.lp1.er.srv.nintendo.net/sentry/get_started) 
and [dd1 for devkits](https://crash-report.wc.dd1.er.srv.nintendo.net/sentry/get_started).
In both cases you can configure Nintendo's servers to start forwarding your crashes directly to Sentry.

If you want to add additional context to your crash dumps, or you want to capture non-fatal events, Sentry offers an SDK specifically for Nintendo Switch.
It allows for adding additional context such as [breadcrumbs](/product/issues/issue-details/breadcrumbs/) and [tags](/product/issues/issue-details/#tags).
To get access to the SDK, please reach out via the [Nintendo Developer Authorization](https://developer.nintendo.com/group/development/getting-started/g1kr9vj6/middleware/sentry) form. 

Support for Switch 2 as well as the original Switch is available.


## Xbox

You can get started using Sentry by [requesting Microsoft Game Development Kit (GDK) Middleware access](https://developer.microsoft.com/en-us/games/support/request-gdkx-middleware).
We'll receive your request and get back to you with the next steps.

Support is available on Xbox Series X|S as well as Xbox One, by adding the Sentry SDK to your game. 
Crash collection as well as non-fatal events can be captured, on devkits as well as retail devices.


## PlayStation

You can get started using Sentry on PlayStation without any changes to your game, on devkits as well as retail devices.

Configuration can be done in your Sentry project settings, on a new page called PlayStation that is made available to you once the middleware verification process is done.

The verification process starts [inside the PlayStation Partners website](https://game.develop.playstation.net/tm/verify/functionalsw) where you can confirm your developer status by clicking on *Confirm status*. 
We'll receive your request and get back to you with the next steps.


Even though crash dump collection doesn't require a Sentry SDK, if you add it, you can get additional context in your crash dumps, as well as capture non-fatal events.
Sentry offers SDK support specifically for PlayStation so you can add context such as [breadcrumbs](/product/issues/issue-details/breadcrumbs/) and [tags](/product/issues/issue-details/#tags).


---

"Nintendo", "Nintendo Switch" are trademarks or registered trademarks of Nintendo.
"Microsoft", "Xbox" are trademarks of the Microsoft group of companies.
"PlayStation", "PS5" are registered trademarks or trademarks of Sony Interactive Entertainment Inc.
