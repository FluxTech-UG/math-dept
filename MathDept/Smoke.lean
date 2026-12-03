import Mathlib
import TauCeti.Analysis.PDE.MaximumPrinciple.Weak

/-!
# Smoke test
Proves that Mathlib and Tau Ceti are wired, the cache applied, and the toolchain matches. If
`lake build` starts printing `Building Mathlib.…` on this file, the cache did not apply: stop and
rerun `lake exe cache get`. Tau Ceti has no binary cache here: the modules this file imports are
built from source.
-/

/-- Smoke test: a Mathlib theorem resolves by name. -/
theorem MathDept.smoke : Irrational (Real.sqrt 2) := irrational_sqrt_two

example (n : ℕ) : n + 0 = n := by simp

open MeasureTheory TopologicalSpace TauCeti TauCeti.PDE in
/-- Smoke test: a Tau Ceti theorem resolves by name and passes the axiom audit. The weak maximum
principle for a coercive divergence-form operator `-div(a ∇u) + b · ∇u + c u` on an open set `Ω`
of `ℝⁿ`: a weak subsolution `u ∈ W^{1,2}(Ω)` whose positive part lies in `W^{1,2}_0(Ω)` is
nonpositive almost everywhere on `Ω`. Restates and applies Tau Ceti's
`TauCeti.PDE.value_nonpos_of_energyFormH1_nonpos`
(`TauCeti/Analysis/PDE/MaximumPrinciple/Weak.lean`). -/
theorem MathDept.smoke_tauceti {ι : Type*} [Fintype ι] {mu : Measure (EuclideanSpace ℝ ι)}
    [mu.IsAddHaarMeasure] {Omega : Opens (EuclideanSpace ℝ ι)}
    {a : EuclideanSpace ℝ ι → Matrix ι ι ℝ} {b : EuclideanSpace ℝ ι → EuclideanSpace ℝ ι}
    {c : EuclideanSpace ℝ ι → ℝ} {u : W1p mu Omega 2}
    (hboundary : W1p.posPart (by norm_num) u ∈ w1p0Submodule mu Omega 2)
    {C : ℝ} (hC : 0 < C)
    (hlower : ∀ w : W1p0 mu Omega 2,
      C * ‖w‖ ^ 2 ≤ energyFormH1 a b c (w : W1p mu Omega 2) (w : W1p mu Omega 2))
    (hu : ∀ v : W1p0 mu Omega 2,
      (∀ᵐ x ∂mu.restrict Omega, 0 ≤ W1p.value (v : W1p mu Omega 2) x) →
        energyFormH1 a b c u (v : W1p mu Omega 2) ≤ 0) :
    ∀ᵐ x ∂mu.restrict Omega, W1p.value u x ≤ 0 :=
  value_nonpos_of_energyFormH1_nonpos hboundary hC hlower hu
