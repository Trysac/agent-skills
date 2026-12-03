# openapi-style-lint

Review an OpenAPI 3.0/3.1 document against a small fixed style guide (ten rules, OAS001 to OAS010: operationIds, kebab-case paths, summaries, tags, path parameters, response descriptions, camelCase properties) and propose safe fixes. Claude reads the spec. Use when reviewing or cleaning an API spec.

This plugin packages one Claude skill, `openapi-style-lint`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Checks that every operation has a camelCase, unique operationId and a summary (OAS001, OAS002, OAS005, OAS009).
- Checks kebab-case paths without trailing slashes and complete path parameter declarations (OAS003, OAS004, OAS007).
- Checks that tags are declared, responses have descriptions and schema properties are camelCase (OAS006, OAS008, OAS010).
- Proposes safe mechanical fixes as a patch or a corrected copy; leaves renames that could break clients to you.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Lint openapi.json against the style guide."
- "Fix the operationIds and trailing slashes in my spec."
- "Which responses are missing descriptions?"

You can also invoke it directly as `/openapi-style-lint:openapi-style-lint`. The step-by-step procedure Claude follows is in `skills/openapi-style-lint/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install openapi-style-lint
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
