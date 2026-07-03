# Abizor Proving Ground

Live proving ground for the Abizor deterministic PR loop.

This repository exists to exercise Abizor against real GitHub surfaces:
real pull requests, real Checks, real merges, and the blocked and
`needs_human` paths that unit fixtures cannot reach.

## What This Repository Is

- A small, real Python project (`wordsmith`) with a normal test suite and
  CI, so the loop has something true to verify.
- A scenario range: each decision path gets a repeatable scenario
  (see `scenarios/README.md`).
- Public on purpose: pull requests here show the Abizor Check and Change
  Record as they really run.

## What This Repository Is Not

- Not product truth. Abizor capability is stated by Abizor release
  metadata, docs, and contracts, never by this repository.
- Not a proof archive. Artifacts here are operational and ephemeral; they
  may be deleted or reset at any time.
- Not part of the Abizor package or its test suite.

## Layout

```text
wordsmith/            seed library under test
tests/                seed library unit tests
scenarios/            scenario matrix for the Abizor loop
.github/workflows/    Build CI and Abizor PR Check
```

## Seed Project

`wordsmith` is a zero-dependency string utility library kept deliberately
small. Its only job is to give the loop real code, real tests, and real
bounded change requests to work on.

Run the tests:

```bash
python3 -m unittest discover
```

## Abizor Check

Pull requests run the Abizor PR check via `Abizor/abizor-check@v1` as a
separate workflow next to the normal Build workflow, following the
quickstart at <https://abizor.dev/quickstart-github-actions.html>.
