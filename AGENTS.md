# Agent contract

- Read `README.md`, `docs/README.md`, and the task queue in `docs/issues/`.
- The site is static and play-and-forget: no accounts, no progress storage, no runtime network calls.
- Keep public data only; never add secrets or personal data.
- Pick the highest-ranked task in `docs/issues/`; open one work PR.
- The PR deletes the task file; merge completes the task.
- Keep limits small: `max_commits` at most 5, `max_file_changes` at most 4.
- Run `bash infra/scripts/ci.sh` before opening a PR.
- Do not add editor or devcontainer configuration.
