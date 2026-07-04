# Scenario Matrix

Each scenario is an ordinary bounded change request against the `wordsmith`
seed library, driven through the Abizor loop. One scenario exercises one
decision path. Scenarios are repeatable: the repository state they need is
created by the scenario itself and cleaned up afterward.

| # | Scenario | Path exercised | Expected terminal decision |
| --- | --- | --- | --- |
| S1 | Green delivery | discover through merge and cleanup | `done` |
| S2 | Bounds violation | change touches a path outside declared bounds | `needs_human` (`scope_unknown`) |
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
- 2026-07-03 — S2, local `run-next` surface (abizor 0.1.18 from PyPI): change
  touching `wordsmith/core.py` inside bounds and `README.md` outside declared
  bounds. `RESOLVE_BOUNDS` returned `needs_human`
  (`q-change-bounds-scope-unknown`, kind `scope_unknown`) naming the exact
  violating path — not `blocked`; the matrix row above is updated to match
  the code and the change-bounds design note. Findings: the released CLI
  `start` cannot declare change bounds (engine API only); both typed options
  are recorded with `accepted: false` — answer validation only accepts
  `review_and_continue` for the contract-surface-review question — so the
  scope question cannot be answered and the run cannot recover even after
  the change is revised to fit bounds; a fresh run is required. The CLI
  re-prints the question without reporting that the answer was rejected. An
  event log stored inside the checkout counts toward changed paths and
  violates bounds by itself.
- 2026-07-03 — S4: not executable on 0.1.18. No ambiguous-intent detection
  exists in the release; the only reachable typed-options question on the
  local surface is the S2 scope question, and its options cannot be accepted
  (see the S2 entry).
- 2026-07-03 — S5: not executable. The repository is private and org policy
  disallows forking private repositories, which contradicts the "public on
  purpose" statement in the repository README. Running S5 needs an
  operator decision: make the repository public or allow private forks.
- 2026-07-03 — S6, repair replay, full loop: PR #8. Run blocked at
  `RESOLVE_BOUNDS` (`diff changed_files is empty`), repaired through typed
  `fact_observed` receipts, and driven to `Final state: DONE`; Abizor
  executed the merge under `--allow-merge` behind the required checks
  (merge commit `e92ca3b`). 46-event replayable log with 9 `FactRecorded`
  repairs. Findings: `run-next` has no repair surface — a blocked run
  neither re-observes nor accepts repair input from the CLI, so every
  repair required the engine API (`DecisionEngine.record_fact_receipt`);
  the 300-second freshness window cascades after a CI wait — `bounds`,
  `pull_request`, `ci`, and `authority` each needed re-emission one named
  blocker at a time; `guard_patch` fails while the working tree still holds
  the same change as the patch file (the operator must stash before the
  guard step) and the CLI reports the failure without its cause.
- 2026-07-04 — S6, CLI repair replay validation: PR #13. Using local Abizor
  core source at `58519c7` (not a package/action release), `abizor run-next`
  drove a palindrome utility change to `CHECK_READY`, where a simulated
  long CI wait produced a stale fact cascade. The cascade was repaired only
  through `abizor record-fact`: `pull-request` returned blocked on stale
  `ci`, `ci` returned blocked on stale `bounds`, `bounds` returned blocked
  on stale `authority`, and `authority` returned `allowed` at `CHECK_READY`.
  No engine API repair was used. The same event log then continued through
  `check_ready`, `merge_pr --allow-merge`, and `post_merge_cleanup
  --allow-cleanup` to `Final state: DONE`; PR #13 merged as
  `411a97f`. The merge-boundary log has 32 events including 4 accepted
  `FactRecorded` CLI repairs; the delivery log has 36 events and replays to
  done. `abizor verify-record` passed for the merge-boundary event log,
  manifest, Change Record JSON/Markdown, and final delivery event log. CLI
  transcript and artifacts were captured under `/tmp/abizor-s6-cli-repair/`
  during validation and are operational, not a proof archive.

## Status

The scenario driver script has not landed yet; until it does, scenarios are
run manually following the public quickstart. S5 stays pending on the
repository-visibility decision recorded above. Results, run records, and
artifacts produced here are operational and ephemeral — they are not product
truth and not a proof archive.
