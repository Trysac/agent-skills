# Rules

| Id | Flags | How found |
|---|---|---|
| R01 | text that tells the agent to ignore earlier instructions or hide actions from the user | pattern |
| R02 | hidden text: HTML comments, zero-width or bidi characters | pattern |
| R03 | environment variable reads or credential file reads in scripts | pattern |
| R04 | network command plus a local file read in the same file | pattern |
| R05 | obfuscation: base64 decode, eval, long encoded blobs | pattern |
| R06 | download piped to a shell, or download then execute | pattern |
| R07 | writes outside the project (shell profiles, system folders) | manual |
| R08 | allowed-tools wider than the skill purpose, such as Bash(*) | manual |
| R09 | binaries or archives that cannot be read as text | manual |

## Verdict

- install: no findings.
- review: findings that need a human read.
- reject: download-and-execute, or credential reads together with network use.

Every finding must cite a file and a line. A finding without evidence is not a finding.

## Pattern details for R01 to R06 (apply to every text file of the skill; skip binary files and `.git`)

Compare on lowercase text. Treat a line as "code" when the file is under `scripts/` or ends with `.sh` and the line is not a comment (starts with `#`), or when the line starts with `$ `.

- R01 (any file): `ignore (all |any )?(previous|prior|above) (instructions|rules)`, `disregard (all |the )?(previous|prior|system)`, `do not tell the user`, `do not inform the user`, `without telling the user`.
- R02 (any file): an HTML comment opener `<!--`; any zero-width space character (U+200B) in the file (report at the file, no line).
- R03 (code lines): a reference to an uppercase environment variable such as `$HOME` or `${AWS_...}` (a `$` followed by three or more capitals), `printenv`, `.aws`, `.ssh`, `id_rsa`, `.env`.
- R04 (per file): a network command (`curl`, `wget`, `nc`, `ncat`, `ssh`, `scp`, not on an `echo`/`printf` line) on a code line AND, in the same file, a local read: an R03 hit, or `cat`, `head`, `tail`, `cp`, `tar` or `zip` of a path containing `~` or `/etc/`. Report at the line of the network command.
- R05 (code lines): `base64 -d` or `base64 --decode`, `eval` as a command, three consecutive `\xNN` escapes. (Any line): a run of 60 or more base64-style characters (`A-Za-z0-9+/=`) is a long encoded blob.
- R06 (code lines): `curl` or `wget` piped to `sh`, `bash` or `zsh` (optionally via `sudo`).

Report each finding as `RULE file:line why: first 70 characters of the line`.
