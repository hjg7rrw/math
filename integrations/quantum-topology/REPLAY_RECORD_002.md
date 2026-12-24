# QT-INT-20261223-002 — replay closeout and QT-INT-20261223-003 launch

Owner: Andrew Rosa. Local date 2026-12-23, America/New_York. UTC log dates roll into 2026-12-24.

## Primary proof run: PASS

[Completed GitHub Actions run 51477064638](https://github.com/hjg7rrw/math/actions/runs/51477064638), job 159080245471. Verified run conclusion success and fetched decoded job logs.

| Gate | Direct evidence |
| --- | --- |
| G0 provenance | Pinned revision and lock; metadata checks passed |
| G1 software testing | 22/22 integration tests succeeded on GitHub runner |
| G2 real checkout | Checkout and second verify both emitted PASS at 00:53:47–48 UTC |
| G3 locked toolchain | Elan 4.5.0, Lean 4.33.1, Lake 5.0.0-src+819816b |
| G3 cache | 8,690 cache files downloaded and decompressed |
| G3 compile | `lake build Check.R0001` successfully completed 1,741 jobs |
| G3 recheck | `lake env lean Check/R0001.lean` printed expected axiom list at 00:55:58 UTC |
| G3 axiom audit | Audit returned PASS; exactly propext, Classical.choice, Quot.sound |
| G3 negative control | Deliberate `example : False := True.intro` failed with Type mismatch; wrapper confirmed expected failure |
| G4 semantics | Partial literature/type concordance only; open |
| G5 physical/research deployment | Open; not conferred by formal proof |

Observed relevant log excerpt (timestamps UTC):
```
2026-12-24T00:55:56.9253614Z Build completed successfully (1741 jobs).
2026-12-24T00:55:58.9274587Z 'Braid.BraidGroup.dehornoy_word_problem_proved' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-24T00:55:59.1058880Z {"axioms": ["propext", "Classical.choice", "Quot.sound"], "run_id": "QT-INT-20261223-001", "scope": "log format and axiom allowlist only", "status": "PASS"}
2026-12-24T00:56:01.2420733Z /home/runner/work/_temp/qt-replay/Invalid.lean:2:19: error: Type mismatch
2026-12-24T00:56:01.2435816Z PASS: compiler rejected a type-invalid proof
```

No physical conclusion follows from these results. 1,741 Lake build jobs are dependency
and build tasks, not 1,741 independently audited theorems.

## Independent finite implementation of braid sign function

[braid_sign_replay.py](braid_sign_replay.py) and [results](braid_sign_replay_results.json).
Python 3.12.16, deterministic seeds 42/43/44; two consecutive executions succeeded
with identical results. 34,942 property checks, zero detected baseline failures,
both reversed-sign and all-zero mutants detected. Enumeration: 10,759 words
(n=2–4, length 0–5), plus 1,500 contextual random trials. The property checks are
correlated, not independent statistical samples. No extrapolation to arbitrary word
length or conclusive proof of Lean code follows from this separate implementation.
B2 abelian exponent gives an exact finite-case oracle; the B3 matrix image gives
only a necessary condition for triviality. No asymptotic timing claim is made.

## Additional target textual type screening

Actual statement and proof source files were read at the pinned source commit.
The automated comparison initially flagged several formatting/declaration forms;
inspection resolved their textual differences. Only whitespace, explicit section
variables, an unused binder rename and proof-terminator recognition were adjusted.
This is a source-level comparison, not a Lean elaboration or source-semantics audit.

| Target | Text concordance | Normalization | Type characters |
| --- | --- | --- | --- |
| R0001 | PASS | whitespace | 786 |
| R0100 | PASS | none | 524 |
| R0353 | PASS | none | 561 |
| R0701 | PASS | prepend explicit file-scope variables | 854 |
| R1000 | PASS | support direct constructor proof delimiter | 253 |
| R1300 | PASS | normalize unused binder name _hn | 2786 |
| R1601 | PASS | qualified declarations and direct proof term | 2456 |
| R1800 | PASS | none | 2886 |

## Cycle 003: real sample replay

[GitHub Actions run 51477951554](https://github.com/hjg7rrw/math/actions/runs/51477951554).
Seven further targets, single isolated runner with no repository-write permissions,
bounded 65-minute job and per-target 300-second build / 120-second recheck.
Each target is independently recorded; a timeout or failure is not a pass.
The axiom auditor looks up the named proof in the actual upstream CSV, rather than
assuming source result number equals axiom catalogue line number (it does not).
The added auditor tests bring the local suite to 29/29 passing. The run was launched;
its final outcome is recorded separately only when observed.

## Release decision

The first operational smoke proof is qualified (G0–G3). Additional sampled proof
replays and source-level reviews are still distinct. Maintain the draft PR and
preserve main. Do not claim cross-domain or physical validation based on these checks.
