# Ignoring Exceptions


Learn how to ignore exceptions by their type when initializing the SDK.


You can ignore exceptions by their type when initializing the SDK:

```csharp
// Add this to the SDK initialization callback
options.AddExceptionFilterForType();
```

```fsharp
// Add this to the SDK initialization callback
options.AddExceptionFilterForType()
```

It works in the whole inheritance chain.
The example above will also filter out `TaskCanceledException` because it derives from `OperationCanceledException`.
