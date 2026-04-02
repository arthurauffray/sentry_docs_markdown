# Breadcrumbs


Learn more about what Sentry uses to create a trail of events (breadcrumbs) that happened prior to an issue.


<!-- Platform-specific content: enriching-events/breadcrumbs-banner -->


Sentry uses _breadcrumbs_ to create a trail of events that happened prior to an issue. These events are very similar to traditional logs, but can record more rich structured data.

This page provides an overview of manual breadcrumb recording and customization. Learn more about the information that displays on the **Issue Details** page and how you can filter breadcrumbs to quickly resolve issues in [Using Breadcrumbs](/product/error-monitoring/breadcrumbs).

> **Learn about SDK usage:** Developers who want to modify the breadcrumbs interface can learn more in our [developer documentation about the Breadcrumbs Interface](https://develop.sentry.dev/sdk/foundations/transport/event-payloads/breadcrumbs/).

## Manual Breadcrumbs

You can manually add breadcrumbs whenever something interesting happens. For example, you might manually record a breadcrumb if the user authenticates or another state change occurs.

Manually record a breadcrumb:

```cpp
USentrySubsystem* SentrySubsystem = GEngine->GetEngineSubsystem();

TMap<FString, FSentryVariant> AdditionalData;
AdditionalData.Add("SomeKey", "SomeValue");

SentrySubsystem->AddBreadcrumbWithParams("Message", "Category", "Type", AdditionalData, ESentryLevel::Info);
```

The same result can be achieved by calling corresponding function in blueprint:

<!-- Image: Add breadcrumb -->

## Automatic Breadcrumbs

The Unreal Engine SDK can capture certain types of breadcrumbs automatically. Those can be enabled using the Sentry configuration window at **Project Settings > Plugins > Sentry**.

<!-- Image: Sentry automatic breadcrumbs -->

## Customize Breadcrumbs

SDKs allow you to customize breadcrumbs through the `before-breadcrumb` hook (the corresponding handler class can be set in the plugin settings).

This hook is passed an already assembled breadcrumb and, in some SDKs, an optional hint. The function can modify the breadcrumb or decide to discard it entirely by returning `nullptr`.

> **Note:** Avoid adding breadcrumbs or logging (for example, via `UE_LOG`) inside the `before-breadcrumb` handler. The SDK prevents recursive calls by skipping reentrant invocations — the breadcrumb will still be captured, but your custom handler won't be called for it.

```cpp
UCLASS()
class UCustomBeforeBreadcrumbHandler : public USentryBeforeBreadcrumbHandler
{
	GENERATED_BODY()

public:
	virtual USentryBreadcrumb* HandleBeforeBreadcrumb_Implementation(USentryBreadcrumb* Breadcrumb, USentryHint* Hint)
    {
        if (Breadcrumb->GetCategory() == "Spammy.Logger")
        {
            // Discard breadcrumb
            return nullptr;
        }

        return Breadcrumb;
    }
};
```
