---
name: k8s-manifest-review
description: "Review rendered Kubernetes manifests (Deployment, StatefulSet, DaemonSet, Job, CronJob, Pod, Role) for missing resources and probes, root and privilege escalation, writable root filesystem, mutable image tags, missing PodDisruptionBudgets and RBAC wildcards, with minimal YAML patches. Claude reads the files; it never contacts a cluster. Use when asked to review or harden a Kubernetes manifest."
---

# Kubernetes manifest review

Review rendered manifests (plain YAML, or the output of a chart or kustomize render saved to a file). Claude works on files only: it never connects to a cluster, never runs `kubectl apply` and runs no program.

## When to use

- The user asks to review, harden or "check" a Deployment, StatefulSet, DaemonSet, Job, CronJob or Pod.
- A manifest has no `resources`, no probes, a `:latest` image or a loose `securityContext`.
- A Role or ClusterRole uses `*` for verbs or resources.
- A Deployment runs more than one replica and the repo has no PodDisruptionBudget.

## Procedure

1. Collect the YAML files (Glob). If the source is a chart, ask for the rendered output and review that, not the template. Split multi-document files on `---`.
2. For each workload read every container (`containers` and `initContainers`) and apply rules R01 to R09 from [references/rules.md](references/rules.md) using the checklist below.
3. For each finding give: the field path, why it matters (one sentence), and a minimal YAML patch from [references/patches.md](references/patches.md).
4. Keep patches small: add only the missing fields, never rewrite the whole manifest. Use placeholders for sizes, probe paths and ports and say so.
5. After the user applies the patch, re-read the file and report what is left.

## Checklist per container

| Rule | Detects | Severity |
| --- | --- | --- |
| SK045-R01 | no `resources.requests` for both cpu and memory, or no `resources.limits.memory` (init containers too) | medium |
| SK045-R02 | no `readinessProbe` or no `livenessProbe` (only `containers`, not initContainers; not for Job and CronJob) | medium |
| SK045-R03 | `runAsNonRoot: true` set neither on the container nor on the pod `securityContext` | high |
| SK045-R04 | `securityContext.allowPrivilegeEscalation: false` not set | high |
| SK045-R05 | `securityContext.readOnlyRootFilesystem: true` not set | low |
| SK045-R06 | image uses `:latest`, has no tag, or has no `@sha256:` digest | medium |
| SK045-R07 | Deployment with `replicas` above 1 and no PodDisruptionBudget whose selector matches its pod labels | medium |
| SK045-R08 | Role or ClusterRole with `*` in `verbs` or `resources` | high |
| SK045-R09 | `automountServiceAccountToken` not set to `false` on the pod spec (unless the pod calls the Kubernetes API) | low |
| manual | `privileged: true`, `hostNetwork: true`, `hostPID: true` or `hostPath` volumes | review |

A CPU limit is not required (it is a choice). Report each finding at the line of the container's `- name:` entry, as `file:line: SK045-Rnn [severity] message`, ordered by line then rule.

## Output

One block per workload: findings ordered by severity, each with the path, the reason and the patch. End with a one-line summary: counts by severity and what was left for the owner to decide.

## Limits

- Static review only: it cannot know the real probe endpoints, resource sizes or which pods a PDB should protect.
- Admission controllers, Pod Security labels and policy engines may enforce more than the manifest shows.
- Anchors, aliases and templated files (Helm templates with `{{ }}`) are not reviewed; ask for rendered output.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
