# Helm chart rules (SK083)

| Id | Check | Detection |
|---|---|---|
| R01 | Values define resources requests and limits and the template renders them | Manual |
| R02 | Image tag is pinned (never `latest`, never empty) | In values.yaml and templates: a `tag:` key that is empty, `latest`, `null` or `~`; an `image:` that is empty, has no tag, or ends in `:latest` (skip values containing `@` digests, and templated values unless they end in `:latest`) |
| R03 | securityContext sets `runAsNonRoot: true`, no privileged containers | Manual |
| R04 | Liveness and readiness probes are defined | Manual |
| R05 | Every `.Values.x` used in templates exists in values.yaml | Build the set of key paths from values.yaml (indentation defines nesting; lists are leaves). For every `.Values.a.b.c` in templates (skip comments), walk the path; report the first segment path not defined, unless an ancestor is a leaf (free-form map or list) |
| R06 | Every top-level value has a comment | Manual |
| R07 | YAML-sensitive strings are rendered with `| quote` | Manual |
