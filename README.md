# The nonnegative orders in Sitnik's exponential remainder problem

**Authors:** Haobo Ma, Wenlin Zhang

Extending Sitnik's first-order inequality (1993) and the second-order consequence of Mehrez–Sitnik's monotonicity theorem (2014), we answer Problem 11 in Sitnik's appendix (arXiv:1608.08784v2, p. 28): orders one and two are exactly the orders whose forward differences of consecutive exponential remainder ratios are nonnegative at every index and positive argument. For every higher order, negative values occur beyond any prescribed index. The proof combines a positive large-argument limit with vanishing differences at large indices. Endpoint limits also give sign changes at every index for all odd orders at least three; exact rational bounds give two positive zeros at index one for even orders four through twelve.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25072971](https://doi.org/10.5281/zenodo.25072971)
- Concept DOI: [https://doi.org/10.5281/zenodo.25072970](https://doi.org/10.5281/zenodo.25072970)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [sitnik-1993-exponential-remainder-differences](https://mathesis-omega-research.apps.chrono-ai.fun/papers/sitnik-1993-exponential-remainder-differences?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). The nonnegative orders in Sitnik's exponential remainder problem. Mathesis, version 2. https://doi.org/10.5281/zenodo.25072971

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c1d3880e32babbe5a94fb7b3da8a028e540d1b53/D5/S3/Analytic/ExpRemainderDifferences.lean) | No public receipt |
| Proposition (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c1d3880e32babbe5a94fb7b3da8a028e540d1b53/D5/S3/Analytic/ExpRemainderDifferences.lean) | No public receipt |
| Lemma (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c1d3880e32babbe5a94fb7b3da8a028e540d1b53/D5/S3/Analytic/ExpRemainderDifferences.lean) | No public receipt |
| Proposition (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c1d3880e32babbe5a94fb7b3da8a028e540d1b53/D5/S3/Analytic/ExpRemainderDifferences.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
