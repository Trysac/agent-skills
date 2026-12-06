# k8s-manifest-review

Review rendered Kubernetes manifests for resources, probes, securityContext, PDB and RBAC; explain each finding and propose a minimal YAML patch. Works on files only, never on a cluster. Use when reviewing Helm or Kustomize output or raw Kubernetes YAML before deploy.

This plugin packages one Claude Code skill, `k8s-manifest-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.2, by José Miguel Gómez.

## What it does

- Reviews rendered Kubernetes manifests for resources, probes, securityContext, PodDisruptionBudget and RBAC.
- Explains each finding and proposes a minimal YAML patch.
- Covers Deployment, StatefulSet, DaemonSet, Job, CronJob, Pod and Role/ClusterRole objects.
- Works on files only: it never connects to a cluster and never runs kubectl.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review this Deployment manifest."
- "Harden the securityContext in these manifests."
- "Does this ClusterRole use wildcards?"

You can also invoke it directly as `/k8s-manifest-review:k8s-manifest-review`. The step-by-step workflow Claude follows is in `skills/k8s-manifest-review/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/k8s-manifest-review/scripts/scan.awk`
- `skills/k8s-manifest-review/scripts/scan.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.


**Files read.** The scripts read only the manifest files or directories you name. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install k8s-manifest-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
