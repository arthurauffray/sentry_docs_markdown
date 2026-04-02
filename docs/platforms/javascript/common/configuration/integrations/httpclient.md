# HttpClient


Captures errors on failed requests from Fetch and XHR and attaches request and response information.


> **Note:** This integration only works inside a browser environment.

_Import name: `Sentry.httpClientIntegration`_

This integration captures errors on failed requests from Fetch and XHR and attaches request and response information.

By default, error events don't contain header or cookie data. You can change this behavior by setting `sendDefaultPii: true` in your root `Sentry.init({})` config.

<!-- Platform-specific content: configuration/http-client -->


> **Note:** Due to the limitations of the Fetch and XHR API, the cookie and header collection for requests and responses is based on best effort. This means that certain headers may be missing in the event created by the integration.

## Options

### `failedRequestStatusCodes`

_Type: `(number|[number, number])[]`_

This array can contain tuples of `[begin, end]` (both inclusive),
single status codes, or a combination of the two.
Default: `[[500, 599]]`

### `failedRequestTargets`

_Type: `(string|RegExp)[]`_

An array of request targets that should be considered, for example `['http://example.com/api/test']` would interpret any request to this URL as a failure. This array can contain Regexes, strings, or a combination of the two.
Default: `[/.*/]`

### `sendDefaultPii`

_Type: `boolean`_

> **Warning:** This option has to be specified on the root Sentry.init options, not the
>   integration options!

This option is required for capturing headers and cookies.
