<!--
When to use: when one API needs a single reference page that lists every endpoint, parameter, response, and error in one place.
When not to use: do not use it to design one new endpoint from scratch (use api-endpoint.md), or to explain a workflow across several APIs (use tutorial.md).
-->

# <API name> — API Reference

Reference for the <API name> API: every endpoint, its parameters, its responses, and its errors. Base URL: `<base URL>`.

## Authentication

- <How to authenticate: scheme, header, and where the credential comes from.>
- <What happens without valid credentials: status code and error body.>

## Conventions

- <Request and response format: e.g. JSON, with dates as ISO 8601 strings.>
- <Pagination: how lists are paged, and the default and maximum page size.>
- <Rate limits: <limit> requests per <period>, and the headers that report usage.>

## Endpoints

### `<METHOD> <path>`

<One sentence: what this endpoint does.>

**Parameters**

| Name | In | Required | Type | Description |
| ---- | -- | -------- | ---- | ----------- |
| `<name>` | <query / path / body> | <yes / no> | <type> | <What it means, and its allowed values.> |

**Response — `<status code>`**

```json
{
  "<field>": "<example value>"
}
```

**Errors**

| Status | Error code | Meaning |
| ------ | ---------- | ------- |
| `<code>` | `<code>` | <When this error is returned, and what the caller should do.> |

## Error format

```json
{
  "error": {
    "code": "<machine-readable code>",
    "message": "<human-readable message>"
  }
}
```

## Versioning

- <Current version: <version>, and how the version is selected.>
