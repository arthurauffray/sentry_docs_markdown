# Context


Custom contexts allow you to attach arbitrary data (strings, lists, dictionaries) to an event.


Custom contexts allow you to attach arbitrary data to an event. Often, this context is shared among any issue captured in its lifecycle. You cannot search these, but they are viewable on the issue page:

<!-- Image: Custom contexts as viewed on the Additional Data section of an event -->


> **Note:** If you need to be able to search on custom data, [use tags](../tags) instead.

## Structured Context

The best way to attach custom data is with a structured context. A context must always be an object and its values can be arbitrary.

Then, use `set-context` and give the context a unique name:

```cpp
USentrySubsystem* SentrySubsystem = GEngine->GetEngineSubsystem();

TMap<FString, FSentryVariant> ContextData;
ContextData.Add("Class", "Paladin");
ContextData.Add("Role", "Taunt");

SentrySubsystem->SetContext("Character", ContextData);
```

The same result can be achieved by calling corresponding function in blueprint:

<!-- Image: Set context -->

Alternatively, this configuration can be provided to the crash reporter [during initialization](/platforms/unreal/configuration/crash-reporter/crash-reporter-client/#configure-the-crash-reporter-attributes).

> **Note:** Sentry's SDK automatically attaches certain context values such as `Engine version`, `Configuration`, and `Target Type`, to name a few, to all events.

There are no restrictions on context name. In the context object, all keys are allowed except for `type`, which is used internally.

Learn more about conventions for common contexts in the [contexts interface developer documentation](https://develop.sentry.dev/sdk/foundations/transport/event-payloads/contexts/).

## Size Limitations

When sending context, _consider payload size limits_. Sentry does not recommend sending the entire application state and large data blobs in contexts. If you exceed the maximum payload size, Sentry will respond with HTTP error `413 Payload Too Large` and reject the event.

The Sentry SDK will try its best to accommodate the data you send and trim large context payloads. Some SDKs can truncate parts of the event; for more details, see the [developer documentation on SDK data handling](https://develop.sentry.dev/sdk/expected-features/data-handling/).

## Additional Data

**Additional Data is deprecated** in favor of structured contexts.

Sentry used to support adding unstructured "Additional Data" via `set-extra`.
