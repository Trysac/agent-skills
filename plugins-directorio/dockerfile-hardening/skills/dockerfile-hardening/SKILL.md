---
name: dockerfile-hardening
description: "Harden and slim Dockerfiles for Go, Rust, JVM and .NET: multi-stage builds, minimal base, non-root user, pinned versions and layer cache order, with a rewrite and explanations. Use when reviewing or improving a Dockerfile."
---

# Dockerfile hardening

Audit and harden `Dockerfile` definitions for Go, Rust, JVM and .NET projects using local file analysis only. Claude reads the Dockerfile and rewrites it with explanations; the user builds and tests the image.

## When to use

- "Make this Dockerfile multi-stage."
- "The container image is too large."
- "This container runs as root, fix it."
- "Optimize the Docker layer cache order."

## When NOT to use

- Scanning built images for CVEs: use an image scanner.
- Kubernetes securityContext and resources: use k8s-manifest-review.
- Stacks other than Go, Rust, JVM and .NET.
- Sandboxing an agent: use agent-sandbox-policy.
- CI build pipeline speed: use gitlab-azure-pipelines-optimizer.

## Procedure

1. Detect the language from manifests: `go.mod`, `Cargo.toml`, `pom.xml` or `build.gradle`, `*.csproj`.
2. Parse the Dockerfile instruction by instruction (skip blank and comment lines) and apply rules SK047-R01 to R05 from [references/rules.md](references/rules.md).
3. Review each finding with the user.
4. Rewrite into a builder stage and a minimal runtime stage using the language patterns in `references/rules.md`.
5. Compare layer order before and after: manifests are copied and dependencies fetched before `COPY . .`.
6. Ask the user to build and test the image locally.
7. Document any intentional exceptions.

## Output

`file:line: RULE message` per finding, then the rewritten Dockerfile and a short explanation per change.

## Limits

Static analysis only; no image build, no CVE scan.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
