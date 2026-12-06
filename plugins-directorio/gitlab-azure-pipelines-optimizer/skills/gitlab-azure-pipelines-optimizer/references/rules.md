# Pipeline rules (SK084)

| Id | Check | Detection |
|---|---|---|
| R01 | Every dependency install has a cache (GitLab `cache:`, Azure `Cache@2`) | Ignoring comments, a line installing with `npm install/ci/i`, `yarn install`, `pnpm install/i`, `pip install`, `bundle install`, `composer install`, `poetry install` or `dotnet restore` while the file has no `cache:` key and no `Cache@<n>` task. Report each install line. |
| R02 | Independent jobs or stages do not wait for each other (`needs`, `dependsOn`) | Manual |
| R03 | The pipeline has `rules:changes` or trigger `paths` | GitLab: no `rules:`, `only:`, `except:` or `workflow:` key anywhere. Azure (file named azure-pipelines*): no `paths:` and no `trigger: none`. Report at line 1: the pipeline runs on every change. |
| R04 | Jobs are `interruptible: true`; Azure uses `autoCancel` and `batch` | Manual |
| R05 | Shallow clone (`GIT_DEPTH`, `fetchDepth: 1`) | Manual |
| R06 | Images use a fixed tag or digest, never `latest` | Manual |

Keep deploy ordering and approvals as they are.
