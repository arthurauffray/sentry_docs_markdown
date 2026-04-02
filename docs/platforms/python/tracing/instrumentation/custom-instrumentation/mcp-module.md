# Instrument MCP Servers


Learn how to manually instrument your code to use Sentry's MCP monitoring.


With Sentry's [MCP monitoring](/ai/monitoring/mcp/), you can track and debug MCP servers with full-stack context. You'll be able to monitor tool executions, prompt retrievals, resource access, and error rates. MCP monitoring data will be fully connected to your other Sentry data like logs, errors, and traces.

As a prerequisite to setting up MCP monitoring with Python, you'll need to first [set up tracing](/tracing/). Once this is done, the Python SDK will automatically instrument MCP servers created with supported libraries. If that doesn't fit your use case, you can use custom instrumentation described below.

## Automatic Instrumentation

The Python SDK supports automatic instrumentation for MCP servers. We recommend adding the MCP integration to your Sentry configuration to automatically capture spans for MCP operations.

- [MCP (Model Context Protocol)](/ai/monitoring/mcp/getting-started/)

## Manual Instrumentation

For your MCP data to show up in Sentry, spans must be created with well-defined names and data attributes. See below for the different types of MCP operations you can instrument.

The [@sentry_sdk.trace()](/platforms/python/tracing/instrumentation/custom-instrumentation/#span-templates) decorator can also be used to create these spans.

## Spans

### Tool Execution Span

Describes MCP tool execution.

The [@sentry_sdk.trace()](/platforms/python/tracing/instrumentation/custom-instrumentation/#span-templates) decorator can also be used to create this span.

- The span's `op` MUST be `"mcp.server"`.
- The span `name` SHOULD be `"tools/call {mcp.tool.name}"`.
- The `mcp.tool.name` attribute MUST be set to the tool's name. (e.g. `"get_weather"`)
- The `mcp.method.name` attribute SHOULD be set to `"tools/call"`.
- All [Common Span Attributes](#common-span-attributes) SHOULD be set.

Additional attributes on the span:

| Data Attribute                  | Type    | Requirement Level | Description                                              | Example                                           |
| :------------------------------ | :------ | :---------------- | :------------------------------------------------------- | :------------------------------------------------ |
| `mcp.tool.name`                 | string  | required          | The name of the MCP tool being called.                   | `"get_weather"`                                   |
| `mcp.method.name`               | string  | recommended       | Should be set to "tools/call".                           | `"tools/call"`                                    |
| `mcp.request.id`                | string  | optional          | The unique identifier for the MCP request.               | `"req_123abc"`                                    |
| `mcp.request.argument.*`        | any     | optional          | Tool input arguments (requires `send_default_pii=True`). | `"San Francisco"` for `mcp.request.argument.city` |
| `mcp.tool.result.content`       | string  | optional          | The result/output content from the tool execution.       | `"The weather is sunny"`                          |
| `mcp.tool.result.content_count` | int     | optional          | The number of items/keys in the tool result.             | `5`                                               |
| `mcp.tool.result.is_error`      | boolean | optional          | Whether the tool execution resulted in an error.         | `True`                                            |


#### Example Tool Execution Span:

```python
import sentry_sdk
import json

sentry_sdk.init(...)

# Example tool execution
tool_name = "get_weather"
tool_arguments = {"city": "San Francisco"}

with sentry_sdk.start_span(
    op="mcp.server",
    name=f"tools/call {tool_name}",
) as span:
    # Set MCP-specific attributes
    span.set_data("mcp.tool.name", tool_name)
    span.set_data("mcp.method.name", "tools/call")

    # Set request metadata
    span.set_data("mcp.request.id", "req_123abc")
    span.set_data("mcp.session.id", "session_xyz789")
    span.set_data("mcp.transport", "stdio")  # or "http", "sse" for HTTP/WebSocket/SSE
    span.set_data("network.transport", "pipe")  # or "tcp" for HTTP/SSE

    # Set tool arguments (optional, if send_default_pii=True)
    for key, value in tool_arguments.items():
        span.set_data(f"mcp.request.argument.{key}", value)

    # Execute the tool
    try:
        result = execute_tool(tool_name, tool_arguments)

        # Set result data
        span.set_data("mcp.tool.result.content", json.dumps(result))
        span.set_data("mcp.tool.result.is_error", False)

        # Set result content count if applicable
        if isinstance(result, (list, dict)):
            span.set_data("mcp.tool.result.content_count", len(result))
    except Exception as e:
        span.set_data("mcp.tool.result.is_error", True)
        raise
```

### Prompt Retrieval Span

Describes MCP prompt retrieval.

The [@sentry_sdk.trace()](/platforms/python/tracing/instrumentation/custom-instrumentation/#span-templates) decorator can also be used to create this span.

- The span's `op` MUST be `"mcp.server"`.
- The span `name` SHOULD be `"prompts/get {mcp.prompt.name}"`.
- The `mcp.prompt.name` attribute MUST be set to the prompt's name. (e.g. `"code_review"`)
- The `mcp.method.name` attribute SHOULD be set to `"prompts/get"`.
- All [Common Span Attributes](#common-span-attributes) SHOULD be set.

Additional attributes on the span:

| Data Attribute                      | Type   | Requirement Level | Description                                                                       | Example                                        |
| :---------------------------------- | :----- | :---------------- | :-------------------------------------------------------------------------------- | :--------------------------------------------- |
| `mcp.prompt.name`                   | string | required          | The name of the MCP prompt being retrieved.                                       | `"code_review"`                                |
| `mcp.method.name`                   | string | recommended       | Should be set to "prompts/get".                                                   | `"prompts/get"`                                |
| `mcp.request.id`                    | string | optional          | The unique identifier for the MCP request.                                        | `"req_456def"`                                 |
| `mcp.request.argument.*`            | any    | optional          | Prompt input arguments (requires `send_default_pii=True`).                        | `"python"` for `mcp.request.argument.language` |
| `mcp.prompt.result.message_content` | string | optional          | The message content from the prompt retrieval (requires `send_default_pii=True`). | `"Review the following code..."`               |
| `mcp.prompt.result.message_role`    | string | optional          | The role of the message (only for single-message prompts).                        | `"user"`, `"assistant"`, `"system"`            |
| `mcp.prompt.result.message_count`   | int    | optional          | The number of messages in the prompt result.                                      | `1`, `3`                                       |


#### Example Prompt Retrieval Span:

```python
import sentry_sdk
import json

sentry_sdk.init(...)

# Example prompt retrieval
prompt_name = "code_review"
prompt_arguments = {"language": "python"}

with sentry_sdk.start_span(
    op="mcp.server",
    name=f"prompts/get {prompt_name}",
) as span:
    # Set MCP-specific attributes
    span.set_data("mcp.prompt.name", prompt_name)
    span.set_data("mcp.method.name", "prompts/get")

    # Set request metadata
    span.set_data("mcp.request.id", "req_456def")
    span.set_data("mcp.session.id", "session_xyz789")
    span.set_data("mcp.transport", "http")
    span.set_data("network.transport", "tcp")

    # Set prompt arguments (optional, if send_default_pii=True)
    for key, value in prompt_arguments.items():
        span.set_data(f"mcp.request.argument.{key}", value)

    # Retrieve the prompt
    prompt_result = get_prompt(prompt_name, prompt_arguments)

    # Set result data
    messages = prompt_result.get("messages", [])
    span.set_data("mcp.prompt.result.message_count", len(messages))

    # For single-message prompts, set role and content
    if len(messages) == 1:
        span.set_data("mcp.prompt.result.message_role", messages[0].get("role"))
        # Content is PII, only set if send_default_pii=True
        span.set_data(
            "mcp.prompt.result.message_content",
            json.dumps(messages[0].get("content"))
        )
```

### Resource Read Span

Describes MCP resource access.

The [@sentry_sdk.trace()](/platforms/python/tracing/instrumentation/custom-instrumentation/#span-templates) decorator can also be used to create this span.

- The span's `op` MUST be `"mcp.server"`.
- The span `name` SHOULD be `"resources/read {mcp.resource.uri}"`.
- The `mcp.resource.uri` attribute MUST be set to the resource's URI. (e.g. `"file:///path/to/resource"`)
- The `mcp.method.name` attribute SHOULD be set to `"resources/read"`.
- All [Common Span Attributes](#common-span-attributes) SHOULD be set.

Additional attributes on the span:

| Data Attribute          | Type   | Requirement Level | Description                                  | Example                       |
| :---------------------- | :----- | :---------------- | :------------------------------------------- | :---------------------------- |
| `mcp.resource.uri`      | string | required          | The URI of the MCP resource being accessed.  | `"file:///path/to/resource"`  |
| `mcp.method.name`       | string | recommended       | Should be set to "resources/read"            | `"resources/read"`            |
| `mcp.request.id`        | string | optional          | The unique identifier for the MCP request.   | `"req_789ghi"`                |
| `mcp.resource.protocol` | string | optional          | The protocol/scheme of the MCP resource URI. | `"file"`, `"http"`, `"https"` |


#### Example Resource Read Span:

```python
import sentry_sdk

sentry_sdk.init(...)

# Example resource access
resource_uri = "file:///path/to/resource.txt"

with sentry_sdk.start_span(
    op="mcp.server",
    name=f"resources/read {resource_uri}",
) as span:
    # Set MCP-specific attributes
    span.set_data("mcp.resource.uri", resource_uri)
    span.set_data("mcp.method.name", "resources/read")

    # Set request metadata
    span.set_data("mcp.request.id", "req_789ghi")
    span.set_data("mcp.session.id", "session_xyz789")
    span.set_data("mcp.transport", "http")
    span.set_data("network.transport", "tcp")

    # Access the resource
    resource_data = read_resource(resource_uri)
```

## Common Span Attributes

The following attributes are common across all MCP span types and SHOULD be set when available:

| Data Attribute      | Type   | Requirement Level | Description                                      | Example                    |
| :------------------ | :----- | :---------------- | :----------------------------------------------- | :------------------------- |
| `mcp.transport`     | string | recommended       | The transport method used for MCP communication. | `"stdio"`, `"sse", "http"` |
| `network.transport` | string | recommended       | The network transport used.                      | `"pipe"`, `"tcp"`          |
| `mcp.session.id`    | string | recommended       | The session identifier for the MCP connection.   | `"a1b2c3d4e5f6"`           |
| `mcp.request.id`    | string | optional          | The unique identifier for the MCP request.       | `"req_123abc"`             |
