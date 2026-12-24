# Repository bootstrap

Status: **staged**. GitHub-side rulesets and secret scanning are applied after
the repository exists.

## Baseline

- Default branch: `main`
- Merge: squash only; linear history; delete branch after merge
- Required review: 1 human approval from the main account
- Force push and branch deletion: denied
- Tags: `v*` protected
- Secret scanning and push protection: GitHub native
- Code owners: `@gardusi-gustavo`
- Public repositories carry public data only

## Machine record

See `infra/config/bootstrap.json`.

```json
{
  "repository": "organization-oss/tile-merge",
  "default_branch": "main",
  "required_approvals": 1,
  "squash_merge": true,
  "linear_history": true,
  "secret_scanning": "pending",
  "tag_pattern": "v*"
}
```
