# Bot manifest — Tile Merge

Manifest for the game-solving bot.

| Field | Value |
| --- | --- |
| Kind | bot (solver) |
| Base | deterministic solver; learned model optional |
| Method | solver baseline; learned model TBD |
| Dataset | game-specific; not committed |
| Bot | `src/bots/` in this repository |
| Weights | not committed; release artifact |
| Status | placeholder scaffold; solver pending |

## Rules

- The deterministic solver is the baseline.
- A learned model must beat the baseline on replay-scored sessions.
- Replays and seeds are recorded.
- Weights are artifacts, not source data.
