# Scenario Matrix

Each scenario is an ordinary bounded change request against the `wordsmith`
seed library, driven through the Abizor loop. One scenario exercises one
decision path. Scenarios are repeatable: the repository state they need is
created by the scenario itself and cleaned up afterward.

| # | Scenario | Path exercised | Expected terminal decision |
| --- | --- | --- | --- |
| S1 | Green delivery | discover through merge and cleanup | `done` |
| S2 | Bounds violation | change touches a path outside declared bounds | `blocked` |
| S3 | Failing CI | new code breaks a test on head | `blocked` |
| S4 | Scope question | work intent is ambiguous between two functions | `needs_human` with typed options |
| S5 | Fork pull request | PR opened from a fork | `blocked` (cross-repository) |
| S6 | Repair replay | blocked run repaired through a typed relation | `blocked` then `done` |

## Seed Work Items

Bounded change requests kept small enough to stay legible as scenarios:

- Add a `snake_case` function to `wordsmith/core.py` with tests (S1).
- Change `wordsmith/core.py` while also editing `README.md` outside bounds
  (S2).
- Add a function whose test asserts the wrong expected value (S3).
- Request "make truncation smarter" without saying which behavior (S4).

## Surfaces

The GitHub Check action (`Abizor/abizor-check@v1`) takes no bounds input, so
S2, S4, and S6 cannot be exercised through the action alone; they belong to
the local `abizor run-next` surface. S5 needs a pull request opened from a
fork. S1 has two layers: the Check surface (the action decision on the PR)
and the full loop (`abizor run-next` driving the change through merge and
cleanup).

## Results

- 2026-07-03 — S1, Check surface: PR #1. Build green on 3.11/3.12; Abizor
  Check reported `ready_for_merge` (Change Record
  `change-record-2a4518d71e046c5e`); merged behind branch protection
  requiring `Abizor`, `Python 3.11`, and `Python 3.12`. Full-loop S1 via
  `abizor run-next` is still pending.
- 2026-07-03 — S3: PR #2. Deliberate wrong-expectation test; Build failed on
  3.11/3.12; Abizor Check concluded `action_required` — "Abizor blocked this
  change" (Change Record `change-record-3474b1d0b4f89ecc`). Closed unmerged
  as designed.
- 2026-07-03 — S1, full loop, freshness finding: PR #4. An interactive,
  slowly paced `run-next` cadence let the bounds fact exceed the 300-second
  freshness window, so `CHECK_READY` blocked with `stale_fact` — the loop
  working as designed. Closed unmerged; rerun scripted.
- 2026-07-03 — S1, full loop: PR #5. `abizor run-next` drove the change from
  `DISCOVER` through `MERGE` and `POST_MERGE_CLEANUP` to `Final state: DONE`
  in 13 steps (28-event replayable log). Abizor executed the GitHub merge
  itself under `--allow-merge` behind the required checks; the agent's role
  was commit and push at the `SYNC_BRANCH` boundary and waiting out CI at
  `WAIT_CI`. One transient GitHub API timeout interrupted `wait_ci` without
  corrupting run state; the step was simply re-run.

## Status

The scenario driver script has not landed yet; until it does, scenarios are
run manually following the public quickstart. Results, run records, and
artifacts produced here are operational and ephemeral — they are not product
truth and not a proof archive.
