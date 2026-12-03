# k8s-manifest-review

Review rendered Kubernetes manifests (Deployment, StatefulSet, DaemonSet, Job, CronJob, Pod, Role) for missing resources and probes, root and privilege escalation, writable root filesystem, mutable image tags, missing PodDisruptionBudgets and RBAC wildcards, with minimal YAML patches. Claude reads the files; it never contacts a cluster. Use when asked to review or harden a Kubernetes manifest.

This plugin packages one Claude skill, `k8s-manifest-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Checks resource requests and limits, readiness and liveness probes (R01, R02).
- Checks securityContext: runAsNonRoot, allowPrivilegeEscalation and readOnlyRootFilesystem (R03 to R05).
- Checks image pinning, PodDisruptionBudgets, RBAC wildcards and service account tokens (R06 to R09), and flags privileged or host-level settings for a human decision.
- Gives a minimal YAML patch per finding; works on files only.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review deployment.yaml for security and reliability gaps."
- "Harden this Deployment: no limits, :latest image."
- "Does my ClusterRole grant too much?"

You can also invoke it directly as `/k8s-manifest-review:k8s-manifest-review`. The step-by-step procedure Claude follows is in `skills/k8s-manifest-review/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install k8s-manifest-review
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
