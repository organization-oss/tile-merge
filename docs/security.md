# Security

## Reporting

Use GitHub private vulnerability reporting for `organization-oss/tile-merge`.
Do not open a public issue for a secret exposure.

## Rules

- No secret is committed. Secrets live in local env files, the system keyring,
  or GitHub Environments.
- Public repositories contain public data only.
- `private` stays on `@gardusi-gustavo` and is never mirrored to a public
  destination.
- Changes arrive by PR with one human approval and squash merge.
- Exposed credentials are rotated, removed from active use, and untracked. Git
  history is not rewritten.
