# Review checklist (A2A v1.0.0), in the order to apply it

Value tests used below. "string" means a JSON string (booleans and numbers are `type` errors);
"non-empty" means not blank after trimming (`empty` otherwise). Missing required key: `missing`.

## URL rule
A URL value must be a non-empty string with a scheme and a host. `https` is accepted. `http` is
accepted only for host `localhost`, `127.0.0.1` or `::1`. Anything else (ftp, no host, http to a
public host) is `invalid_url` (error).

## Media type rule
Non-empty string of the form `type/subtype`; each part starts with a letter or digit and may then
contain letters, digits and `!#$&^_.+-`, case-insensitive. Otherwise `invalid_media_type`.
Regex: `^[a-z0-9][a-z0-9!#$&^_.+-]*/[a-z0-9][a-z0-9!#$&^_.+-]*$` (ignore case).

## Checks

1. Root must be an object (`type` at path `""`).
2. Top-level keys outside this list: `unknown_field` warning at that key: name, description,
   supportedInterfaces, version, capabilities, defaultInputModes, defaultOutputModes, skills,
   provider, documentationUrl, securitySchemes, securityRequirements, signatures, iconUrl.
3. `name`, `description`, `version`: required, non-empty strings.
4. `supportedInterfaces`: required list. Each item an object; unknown keys (other than `url`,
   `protocolBinding`, `protocolVersion`, `tenant`) are warnings at `supportedInterfaces[i].key`.
   - `url`: required, URL rule.
   - `protocolBinding`: required non-empty string; value not in `JSONRPC`, `GRPC`, `HTTP+JSON` gives
     `unknown_binding` (warning).
   - `protocolVersion`: required non-empty string.
   - `tenant`: optional; if present, non-empty string.
5. `capabilities`: required object. Unknown keys (other than `streaming`, `pushNotifications`,
   `extendedAgentCard`, `extensions`) are warnings. `streaming`, `pushNotifications`,
   `extendedAgentCard` must be booleans (null accepted). `extensions` must be a list (null accepted).
6. `defaultInputModes`, `defaultOutputModes`: required lists; each element follows the media type rule
   (path `defaultInputModes[i]`).
7. `skills`: required list of objects. Unknown keys (other than `id`, `name`, `description`, `tags`,
   `examples`, `inputModes`, `outputModes`, `securityRequirements`) are warnings.
   - `id`, `name`, `description`: required non-empty strings. A repeated `id` gives
     `duplicate_skill_id` at `skills[i].id` of the later one.
   - `tags`: required list; every element a non-empty string (path `skills[i].tags[j]`).
   - `examples`: optional list of non-empty strings.
   - `inputModes`, `outputModes`: optional lists of media types.
   - `securityRequirements`: optional object or list.
8. `provider` (optional): object; unknown keys other than `organization`, `url` are warnings;
   `organization` required non-empty string; `url` required, URL rule.
9. `documentationUrl`, `iconUrl` (optional): URL rule.
10. `securitySchemes`, `securityRequirements`, `signatures` (optional): each must be an object or a list
    (`type` otherwise); no deeper checks.

Rules checked against A2A specification v1.0.0.
