# Spec file for `build`

A JSON object using the same camelCase names as the card. Required: `name`, `description`,
`version`, at least one entry in `interfaces` and in `skills`.

```json
{
  "name": "SearchAgent",
  "description": "Finds documents and code",
  "version": "1.0.0",
  "interfaces": [
    {"url": "<agent endpoint URL>", "protocolBinding": "JSONRPC", "protocolVersion": "1.0"}
  ],
  "skills": [
    {"id": "search", "name": "Search", "description": "Search docs", "tags": ["docs", "kb"]}
  ],
  "capabilities": {"streaming": true},
  "defaultInputModes": ["text/plain"],
  "defaultOutputModes": ["text/plain"],
  "provider": {"organization": "Example Org", "url": "<provider website URL>"}
}
```

Optional keys: `capabilities` (`streaming`, `pushNotifications`, `extendedAgentCard`), `tenant` in an
interface, `examples`, `inputModes` and `outputModes` in a skill, `provider`, `documentationUrl`,
`iconUrl`. Default modes are `["text/plain"]`. `interfaces` becomes `supportedInterfaces` in the
card. Keys are written sorted, two-space indentation.
