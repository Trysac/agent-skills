# Verification rules

| Id | Check |
|---|---|
| SK024-R01 | Every backticked command that starts with `go `, `cargo `, `mvn `, `./mvnw `, `gradle `, `./gradlew `, `dotnet ` or `make ` exists in the manifests, Makefile or CI workflows (exact match). |
| SK024-R02 | Every non-empty line outside code fences carries `<!-- source: file:line -->` with a real file and line. |
| SK024-R03 | No generic filler: `write clean code`, `follow best practices`, `keep it simple` (case-insensitive). |
| SK024-R04 | At most 40 lines in total. |
| SK024-R05 | Exactly one supported stack: go, rust, jvm or dotnet. |
| SK024-R06 | No unmarked network or destructive commands (command-line HTTP download tools, `rm -rf`, `git reset --hard`, `git push --force`) unless the line contains `[UNSAFE: CONFIRMED]` after the user confirmed it. |

Report findings as `file:line: RULE message`. A clean pass means all six rules hold.
