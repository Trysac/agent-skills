# Hardening rules (SK047)

## SK047-R01 non-root USER in the final stage
- The final `FROM` stage must set a `USER` whose name or uid (the part before any `:`) is not empty, `root` or `0`. Example: `USER 65532:65532`.
- Report at the last USER line, or at the final FROM if none.

## SK047-R02 pinned base images
- Every `FROM` image (skip `scratch` and aliases of earlier stages) needs a tag other than `latest` on its last path segment (for example `golang:1.22-alpine3.20`), or an `@sha256:` digest. Skip a `--platform=` flag when reading the image.

## SK047-R03 no compiler or SDK in the final stage
- The final stage image must not contain `golang`, `rust`, `maven`, `gradle`, `dotnet/sdk`, or `jdk` (unless the name also contains `jre`). Use a multi-stage build with a slim runtime image.

## SK047-R04 layer cache order
- Within a stage, a `COPY . .` or `COPY ./` (without `--from`) that comes before the dependency step is a finding. Dependency steps: `go mod download`, `cargo fetch`, `dependency:go-offline`, `dotnet restore`. Also flag when a build command (`go build`, `cargo build`, `mvn package`, `dotnet publish`) follows a full copy with no earlier manifest copy and no dependency fetch.
- Fix: copy only the manifest (`go.mod`/`go.sum`, `Cargo.toml`/`Cargo.lock`, `pom.xml`, `*.csproj`), fetch dependencies, then `COPY . .`.

## SK047-R05 companion .dockerignore
- A non-empty `.dockerignore` must sit next to the Dockerfile whenever it has a `COPY`/`ADD` without `--from`. It should exclude `.git`, build outputs (`target/`, `bin/`, `obj/`) and local credential files.

## Rewrite patterns
- Go: builder `golang:<version>`, static build, runtime `scratch` or distroless static, non-root user.
- Rust: builder `rust:<version>`, runtime distroless cc or slim, non-root.
- JVM: builder `maven` or `gradle` with a JDK, runtime a JRE image, non-root.
- .NET: builder `dotnet/sdk`, runtime `dotnet/aspnet` or `runtime`, non-root.
