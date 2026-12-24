# Quantum topology — external formal verification integration

**Run ID:** QT-INT-20261223-001 | **Date:** 2026-12-23 | **Owner:** Andrew Rosa  
**Status:** G0–G3 passed for the R0001 root smoke proof in a real GitHub-hosted replay; additional domains and source-level qualification remain open. See [REPLAY_RECORD_002.md](REPLAY_RECORD_002.md) for the successor record.

This directory adds an independent, opt-in verification workspace to the mathematics
repository. It does not alter the existing Lean project or its toolchain and does not
vendor the 356,343 upstream Lean files. The source dependency is fetched into a
separate checkout only when an operator requests it. No automatic build or install is introduced into main. Two bounded opt-in qualification workflows are restricted to the isolated integration branch.

## Source and provenance

- Upstream: [formal-math-library/quantum-topology](https://github.com/formal-math-library/quantum-topology),
  maintained by David Jordan and Shayne Longpre.
- Exact upstream revision, Lean toolchain and Mathlib revision: [upstream.lock.json](upstream.lock.json).
  Commit identifiers are essential for reproducibility, not integrity certificates.
- Upstream source license: Apache-2.0; English text: CC BY 4.0.
  Preserve upstream license/notice/attribution files and separately licensed third-party
  components in any future redistribution. This integration only references upstream.
- Original proof catalogue, bibliography and fault ledgers remain upstream. Consult
  `pinnacles/results.csv`, `pinnacles/axioms.csv`, `audit/known-faults.csv`,
  `pinnacles/openly-stated-differences.csv`, and `BIBLIOGRAPHY.md`.

## Runbook

Requirements: Python 3.10+ and Git for the checkout/preflight; a fresh disposable
Linux VM or equivalent isolation, trusted TLS access to GitHub, sufficient disk/RAM,
and a separately installed trusted elan/Lake toolchain for the optional Lean replay.
Do not expose SSH keys, tokens, private research, or writable host mounts to the
build. The upstream security notice explicitly warns that Lean files and scripts can
execute code during compilation. Review upstream and dependency configurations before
building. Do not disable TLS verification.

From the parent repository's root, run:

```bash
python3 -m unittest discover -s integrations/quantum-topology -p 'test_*.py' -v
integration="$(pwd)/integrations/quantum-topology"
work="$(mktemp -d)"
python3 "$integration/integrate.py" checkout "$work/upstream"
python3 "$integration/integrate.py" verify "$work/upstream"
```

The checkout is detached at the pinned revision. It refuses to overwrite any existing
destination. A failed checkout may leave a partial directory; inspect and discard only
that disposable directory, then retry in a fresh destination. No fallback to a moving
branch is permitted. The verifier checks origin, commit, tracked/nonignored status,
toolchain, Mathlib manifest, smoke target and required metadata. It does not certify
ignored files, installed tooling, source safety or the transitive proof graph.

### Optional real Lean smoke replay (completed on the isolated hosted runner; rerun locally as needed)

Inside the isolated build environment only, execute the following after successful
preflight. The upstream README documents the cache and individual check target.

```bash
set -euo pipefail
cd "$work/upstream/library"
lean --version | tee "$work/lean-version.log"
lake --version | tee "$work/lake-version.log"
lake exe cache get 2>&1 | tee "$work/cache.log"
lake build Check.R0001 2>&1 | tee "$work/build.log"
lake env lean Check/R0001.lean 2>&1 | tee "$work/axioms.log"
python3 "$integration/integrate.py" audit-log "$work/axioms.log"
```

Expected target: the proof of Dehornoy's braid-group word problem, with printed
axioms limited to the three names in the lock. The axiom log checker is a narrow
format/allowlist test, not a substitute for a fresh successful compiler exit status
and trusted Lean environment. Preserve all logs, exit codes, tool versions and
resource measurements in a new run record. If the cache retrieval or build fails,
report a blocked qualification; do not change the upstream dependency silently.

## Acceptance gates

| Gate | Evidence needed |
| --- | --- |
| G0 — provenance | Exact revision, toolchain, Mathlib pin, upstream metadata |
| G1 — integration | Offline test suite and negative controls, no existing file changes |
| G2 — checkout | Fresh actual upstream checkout and successful preflight |
| G3 — smoke proof | Successful cache/build/recheck and expected axiom report |
| G4 — semantics | Independently compare statement, definitions and proof to the cited mathematics |
| G5 — research adoption | Review claim-level suitability and record limitations; separate physical validation |

G0/G1 do not imply G2–G5. Do not label the whole library verified based on one smoke
target. Upstream distinguishes deliberately admitted statement declarations from
separately checked proof declarations; a raw text count of `sorry` is not a proof audit.
Even a genuine Lean proof gives a formal consequence of definitions/assumptions, not
experimental evidence of a physical mechanism.

## Update and rollback

Update the lock only on another isolated integration branch, repeat G0–G5 as relevant,
record upstream changes and retain the old lock/records. Rollback consists of closing
the unmerged PR or reverting only the integration additions after a deliberate merge;
the standalone checkout can be discarded independently. See [VERIFICATION.md](VERIFICATION.md) for the initial historical record and [REPLAY_RECORD_002.md](REPLAY_RECORD_002.md) for the successor qualification.
