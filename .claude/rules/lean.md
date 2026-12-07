---
paths: ["MathDept/**", "MathDept.lean", "lakefile.toml", "lean-toolchain", "lake-manifest.json", "audit/**", "scripts/AxiomAudit.lean"]
---

## Lean work: Mathlib and Tau Ceti, the audit

- **Tau Ceti** (Apache 2.0, formal mathematics on top of Mathlib, strong in analysis and
  PDE: the Dirichlet problem, the weak Laplacian, Green functions, the Poisson integral,
  maximum principles, Harnack) is a dependency beside Mathlib, pinned in `lakefile.toml`
  at its release tag matching the toolchain. It has no binary cache here, so only the
  modules our files import are built, from source.
- **A version step** moves Mathlib, Tau Ceti and `lean-toolchain` together, to the
  release tags of one toolchain, and ends with `make lean`: the cached audit records both
  revisions, and its digest covers `lean-toolchain` and `lake-manifest.json`, so it reads
  as stale until then.
- **The audit is the real fence**; the `sorry` grep is only the cheap first pass. A
  `sorryAx` that reaches a Result through an imported conjecture is invisible to grep and
  fails the audit. On the pinned toolchain a `native_decide` proof surfaces as a
  generated per-declaration axiom: copy the axiom name from what `make lean` reports into
  its `audit/axiom-allowlist.txt` line rather than guessing it.
- File layout and the fence's two layers: `docs/CONVENTIONS.md`, "Lean file conventions"
  and "`sorry` fence".
