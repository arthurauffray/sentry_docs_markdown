# Anthropic


Adds instrumentation for the Anthropic SDK.


> **Warning:** For meta-framework applications running on both client and server, we recommend **setting up the integration manually** using the [`instrumentAnthropicAiClient` wrapper](#manual-instrumentation) to ensure consistent instrumentation across all runtimes.


  ## Automatic Instrumentation

  _Import name: `Sentry.anthropicAIIntegration`_

  
    > **Note:** If you are using a different runtime (like Bun, Cloudflare Workers or a Browser) or experiencing missing spans, you need to use **[Manual Instrumentation](#manual-instrumentation)** to explicitly wrap your AI client instance instead.
  

  The `anthropicAIIntegration` adds instrumentation for the [`@anthropic-ai/sdk`](https://www.npmjs.com/package/@anthropic-ai/sdk) API to capture spans by wrapping Anthropic SDK calls and recording LLM interactions.

  In Node.js runtimes, this integration is enabled by default and automatically captures spans for Anthropic SDK calls (requires Sentry SDK version `10.28.0` or higher).

  To customize what data is captured (such as inputs and outputs), see the [Options](#options) in the Configuration section.


  ## Manual Instrumentation

  _Import name: `Sentry.instrumentAnthropicAiClient`_

  The `instrumentAnthropicAiClient` helper adds instrumentation for the [`@anthropic-ai/sdk`](https://www.npmjs.com/package/@anthropic-ai/sdk) API to capture spans by wrapping Anthropic SDK calls and recording LLM interactions with configurable input/output recording. You need to manually wrap your Anthropic client instance with this helper.

  See the example below:

  ```javascript
  import Anthropic from "@anthropic-ai/sdk";

  const anthropic = new Anthropic({
  apiKey: "your-api-key", // Warning: API key will be exposed in browser!
});

  const client = Sentry.instrumentAnthropicAiClient(anthropic, {
  recordInputs: true,
  recordOutputs: true,
});

  // Use the wrapped client instead of the original anthropic instance
  const response = await client.messages.create({
  model: "claude-3-5-sonnet-20241022",
  max_tokens: 1024,
  messages: [{ role: "user", content: "Hello!" }],
});
  ```

  To customize what data is captured (such as inputs and outputs), see the [Options](#options) in the Configuration section.


## Configuration

### Options

The following options control what data is captured from Anthropic SDK calls:

#### `recordInputs`

_Type: `boolean` (optional)_

Records inputs to Anthropic SDK calls (such as prompts and messages).

Defaults to `true` if `sendDefaultPii` is `true`.

#### `recordOutputs`

_Type: `boolean` (optional)_

Records outputs from Anthropic SDK calls (such as generated text and responses).

Defaults to `true` if `sendDefaultPii` is `true`.

**Usage**


  Using the `anthropicAIIntegration` integration for **automatic instrumentation**:

  ```javascript
  Sentry.init({
  dsn: "_YOUR_DSN_HERE_",
  // Tracing must be enabled for agent monitoring to work
  tracesSampleRate: 1.0,
  streamGenAiSpans: true,
  integrations: [
  Sentry.anthropicAIIntegration({
  // your options here
}),
  ],
});
  ```


  Using the `instrumentAnthropicAiClient` wrapper for **manual instrumentation**:

  ```javascript
  const client = Sentry.instrumentAnthropicAiClient(anthropic, {
  // your options here
});
  ```


## Supported Operations

By default, tracing support is added to the following Anthropic SDK calls:

- `messages.create()` - Create messages with Claude models
- `messages.stream()` - Stream messages with Claude models
- `messages.countTokens()` - Count tokens for messages
- `models.get()` - Get model information
- `completions.create()` - Create completions (legacy)
- `models.retrieve()` - Retrieve model details
- `beta.messages.create()` - Beta messages API

Streaming and non-streaming requests are automatically detected and handled appropriately.

## Supported Versions

- `@anthropic-ai/sdk`: `>=0.19.2 <1.0.0`
