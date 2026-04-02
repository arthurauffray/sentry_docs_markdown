# RequestData


Adds data from incoming requests to transaction and error events that occur during request handling done by the backend. (default)


_Import name: `Sentry.Integrations.RequestData`_

This integration adds data from incoming requests to transaction and error events that occur during request handling done by the backend.

> **Warning:** Please note that this integration is only available on the server.

## Options:

- `include` (object)

Controls what types of data are added to the event:

```javascript
```

- `transactionNamingSchema` (string)

Controls how the transaction will be reported. Options are 'path' (`/some/route`),
'methodPath' (`GET /some/route`), and 'handler' (the name of the route handler
function, if available).
Defaults to `methodPath`
