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

## Status

The scenario driver script has not landed yet; until it does, scenarios are
run manually following the public quickstart. Results, run records, and
artifacts produced here are operational and ephemeral — they are not product
truth and not a proof archive.
