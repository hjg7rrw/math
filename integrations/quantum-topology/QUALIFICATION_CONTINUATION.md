# QT-INT-20261223-002 — operational qualification continuation

Owner: Andrew Rosa. Date: 2026-12-23 (America/New_York).

## Isolated replay

- [GitHub Actions run 51477064638](https://github.com/hjg7rrw/math/actions/runs/51477064638).
- Workflow: `.github/workflows/quantum-topology-replay.yml`.
- Standard ephemeral GitHub-hosted Ubuntu 24.04 runner, 45-minute timeout, no repository token permissions; no repository checkout credentials or secrets passed. Trigger limited to integration branch and explicit workflow/lock paths. Elan release v4.5.0, Lean and Mathlib pinned in lock. No main merge.
- Initial observed state: setup and offline integration tests succeeded; real checkout in progress. All subsequent steps remain unqualified until completed run and logs are inspected.
- Real proof replay must retain an exit-success compiler run, exact allowlisted axiom report for the proved declaration, and failed explicit ill-typed proof as a negative control. A infrastructure, import, or resource error is not a successful negative control.

## R0001 preliminary semantic cross-check (bounded)

Pinned source: `library/Canon/Braid/Dehornoy/Statements.lean`, `library/Canon/Braid/Dehornoy/Proofs/WordProblem.lean`, `library/Check/R0001.lean`. Read these actual files via GitHub at the lock revision. Extracted the declared proposition types by splitting at the named declarations and their proof terminators, normalised whitespace, and compared them: exact equality (786 characters each). This is textual concordance, not kernel checking.

Literature:
1. J. Birman, K. H. Ko, S. J. Lee, *A New Approach to the Word and Conjugacy Problems in the Braid Groups*, Advances in Mathematics 139 (1998), pp. 322–353, [DOI 10.1006/aima.1998.1761](https://doi.org/10.1006/aima.1998.1761), [author-hosted published PDF](https://www.math.columbia.edu/~jb/bkl-newpres.pdf), Remark 1.1.
2. P. Dehornoy, *Braid Groups and Left Distributive Operations*, Trans. AMS 345 (1994), 115–151, [author's publication list](https://dehornoy.lmno.cnrs.fr/papers.html).
3. P. Dehornoy et al., *Why are braids orderable?*, [updated author-hosted text](https://dehornoy.lmno.cnrs.fr/Books/Ordering/Dhr.pdf), Ch. V, Cor. 1.8 and Def. 1.11.

| Claim | Result |
| --- | --- |
| Braid ordering leads to a word-problem algorithm | Supported by Birman–Ko–Lee Remark 1.1 and Dehornoy's literature |
| Strict total left order and sign trichotomy | Consistent with stated Dehornoy theory; formal definitions and dependent proofs require separate audit |
| Identical formal proposition for statement and proved declaration | Textual PASS |
| Actual algorithm in source | Free-group Artin action/sign readout, not historical handle reduction, explicitly acknowledged in proof comments |
| Exponential time of Dehornoy's algorithm | Not proved by the formal declaration. Checked published Remark 1.1 and arXiv:math/9712211v2; neither remark gives that bound. The introductory exponential discussion in the published paper concerns other approaches. Do not attribute this complexity claim to that remark; the precise source of the upstream catalogue's cost statement needs further checking. |
| Entire cited result semantically equivalent | OPEN; no full review of formal group/positivity definitions, Larue lemma or proof dependencies, no reviewer certification |

## Stratified convenience sample for subsequent stages

Selected from separated catalogue index regions at the pinned commit, not a random or statistically representative sample. Each listed check file was read; each compares named proof type against statement and prints the proof axioms. No additional theorem was independently compiled in this screen.

| Check | Domain | Candidate |
| --- | --- | --- |
| R0001 | Braids | Dehornoy braid-word problem |
| R0100 | Knot concordance | Fox–Milnor theorem |
| R0353 | Knot invariants | Alexander polynomial via Seifert matrix |
| R0701 | Tensor categories | Morita invariance of Drinfeld centre |
| R1000 | Surface topology | Curve complex hyperbolicity |
| R1300 | Topological phases | Ogata index existence for split states |
| R1601 | Field theory | Classical BV observables and factorization algebra |
| R1800 | Derived geometry | Quasi-coherent sheaves on classifying stacks |

Promotion order: G2 actual checkout; G3 smoke proof + negative control; then separate bounded runs on the seven additional targets, capture real compiler logs and exact printed axiom names, compare to upstream catalogue, and conduct individual definition/source audits. Select no additional targets solely because their upstream metadata says proved. Record resource failures, don't silently change pins or infer physical validity. G4 remains OPEN and G5 remains OPEN.
