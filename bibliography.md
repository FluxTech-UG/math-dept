# Bibliography

Citations only. Nothing here is paraphrased or summarized: an entry records
what a source is, what one neutral line it is used for, whether Mathlib already
carries the result, and which ledger entries rest on it. The reading itself
lives in an extract in the private repo, never here.

`Kind` decides how much weight a claim may carry. A `cited` ledger entry rests
only on `paper`, `book`, `notes`, or `mathlib`. A `forum` post or a `draft` may
seed a conjecture and may be recorded here, but it is never the sole evidence
for a citation.

Mathlib sources are tagged `[Mathlib-<Area>]`, with the Mathlib revision on the
Source line, because a declaration name that resolved at one revision may not at
another.

## Topic Index

| Topic | What You'll Find | Connects To | Key Tags |
|-------|-----------------|-------------|----------|
| Fisher information and curvature matrices | Fisher as expected score outer product and as negative expected Hessian; GGN equals Fisher under exponential-family natural parameters; the empirical Fisher and why it differs | natural gradient updates, PSD matrices, Kronecker products | `Martens2020` |
| Statistical asymptotics | QMLE consistency to the KL minimizer, sandwich covariance, information matrix equivalence and its test | Fisher information vs empirical Fisher; exponential-family Hessian identities | `White1982` |
| Information bottleneck | Variational compression retaining information about a target; self-consistent Gibbs fixed point with KL distortion; second-variation criterion for representation phase transitions; the hard-assignment (entropy) variant and the family interpolating soft and hard | rate-distortion, deterministic annealing, rate-regularized gating | `TishbyPereiraBialek1999`, `WuFischer2020`, `StrouseSchwab2017` |
| Deterministic annealing and clustering phase transitions | Free energy F = D - TH, Gibbs associations, and the critical temperature of a cluster split, T_c = 2 lambda_max of the cluster covariance (a necessary condition) | symmetric-matrix eigenvalues, principal components, Hessian positive-definiteness | `RoseGurewitzFox1990`, `Rose1998` |
| Learning efficiency bounds | Information acquired by a learner bounded by its total entropy production; the efficiency it defines is at most one | thermodynamic analogies for loss-decrement ratios | `GoldtSeifert2017` |
| Relative entropy and thermodynamic bounds | Nonequilibrium free energy as KL divergence to a Gibbs state; second law and work bounds between nonequilibrium endpoints; the survey that collects them | KL divergence, Markov chains with local detailed balance | `EspositoVanDenBroeck2011`, `ParrondoHorowitzSagawa2015` |
| Effective temperature and Carnot-form bounds | Per-level-pair effective temperature of a stationary non-Gibbs state, and the efficiency bound in its extreme effective temperatures | log-sum inequalities, Gibbs states | `DeLiberatoUeda2011` |
| Coarse-graining and closed macro dynamics | A blockwise projection from micro states to macro states that commutes with the dynamics, so the macro update is closed; the supercell construction for cellular automata; instances of one micro rule with distinct exact coarse-grainings at different block sizes | semiconjugacy of maps, quotient dynamics, projection-operator methods | `IsraeliGoldenfeld2006`, `IsraeliGoldenfeld2004` |
| Generalized Gibbs ensembles | The maximum-entropy state with one Lagrange multiplier per conserved quantity of an integrable model; its numerical test on lattice hard-core bosons and its observation in a split one-dimensional Bose gas | maximum-entropy states under constraints, Gibbs states, non-uniqueness of the macrovariable set | `Langen2015`, `Rigol2007`, `Kinoshita2006` |
| Numerical integration of ODEs | The derivative of a Runge-Kutta solution with respect to its initial value equals the same method applied to the variational equation; symplecticity of Runge-Kutta methods from conservation of quadratic invariants | chain rule through compositions, ODE flows and their linearization, discrete sensitivities | `Hairer1999` |
| Memory and conditioning in regulatory network models | Simulation surveys of memory types (UCS-based, pairing, transfer, associative, consolidation) under stimulus-clamp training protocols, in Boolean gene regulatory networks and in ODE pathway models, against random networks | input-driven dynamical systems, attractors and basins, Boolean networks | `BiswasManickaHoelLevin2021`, `BiswasClawsonLevin2022` |
| Physiological adaptation in regeneration | Experimental record of planarians regenerating a head insensitive to a potassium-channel blocker, its time course, its loss in water, and the transcriptional and pharmacological data behind it | membrane-potential models, ion-channel conductances, regulatory network memory | `EmmonsBell2019` |
| Averaging and slow-fast systems | First-order averaging over one fast angle with angle-dependent frequency on the time scale 1/epsilon; averaged slow drift along a normally hyperbolic manifold of periodic orbits, generalising the Pontryagin-Rodygin theorem | Gronwall estimates, near-identity transformations, Floquet theory, invariant manifolds | `SandersVerhulstMurdock2007`, `RinkVoWechselberger2025` |
| Scalar conservation laws and entropy solutions | The entropy-inequality definition of a bounded generalized solution, L^1 stability on characteristic cones, uniqueness, and existence as the almost-everywhere limit of vanishing viscosity; the L^1 error of the viscosity method of order the square root of viscosity times time, times the total variation of the data | Burgers equation, parabolic regularization, functions of bounded variation, L^1 contraction | `Kruzhkov1970`, `Kuznetsov1976` |
| Rational approximation of Stieltjes functions | Skeleton approximation of the resolvent kernel with prescribed real poles, the Zolotarev ratio with prescribed poles and its Möbius invariance, and pole choices with geometric rates for Cauchy-Stieltjes matrix functions | rational Krylov methods, Zolotarev problems, Möbius transformations, Cauchy matrices | `MasseiRobol2021` |
| Zolotarev numbers and displacement structure | The Zolotarev number of two sets and its Möbius invariance, explicit bounds for two real intervals in the Grötzsch function and in the cross-ratio, the disk case, and singular value bounds for Cauchy, Pick, Löwner, Krylov and positive definite Hankel matrices | rational approximation, elliptic integrals, Sylvester equations, numerical rank | `BeckermannTownsend2019` |
| The divergence equation on bounded domains | A right inverse of the divergence from mean-zero L^p functions into W_0^{1,p} on bounded John domains, Lipschitz domains included, with its W^{1,p} bound; the Korn inequality as a consequence; the uniform interior cone condition implies the John condition with a bound on its constant; a decomposition of mean-zero integrable functions over a tree of subdomains, and the divergence solvable on a union covered by such a tree, with its constant | Stokes pressure, Bogovskii operator, Calderón-Zygmund operators | `AcostaDuranMuschietti2006`, `MagnaniniPoggesi2024`, `LopezGarcia2014` |
| Unbounded self-adjoint operators and closed forms | The self-adjoint operator of a closed semibounded form, the orthonormal eigenbasis of an operator with compact resolvent, min-max and the eigenvalue shift under a bounded perturbation, relatively bounded perturbation, analytic continuation of a simple eigenvalue, tensor-product bases | Lax-Milgram, Rayleigh quotients, Sobolev spaces | `Kato1976`, `ReedSimon1980`, `ReedSimon1978` |
| Stieltjes representations and bounds for two-component media | The effective coefficient of a two-component random medium as a Stieltjes transform of a positive measure on [0, 1]; its range of values over measures with prescribed moments, bounded by circular arcs; Padé approximants to Stieltjes series | moment problems, Chebyshev systems, Herglotz functions, rational approximation of Stieltjes functions | `GoldenPapanicolaou1983`, `Milton1981`, `BakerGravesMorris1996` |
| Regular Sturm-Liouville problems | Separated boundary conditions on a compact interval; simple eigenvalues accumulating only at infinity with an orthonormal eigenbasis; ordering, lowest eigenvalue and zero count by Prüfer angles | compact symmetric operators, Green functions, Rayleigh quotients | `Teschl2012` |
| Classical maximum principles and potential theory | The Hopf boundary point lemma and the strong maximum principle for non-divergence elliptic operators with first-order terms; the mean value property and its converse for continuous functions; C^2 regularity of the Newtonian potential of a bounded Hölder density | harmonic functions, Poisson integral, fundamental solution of the Laplacian | `GuerraOrriols2026`, `Viaclovsky2004`, `Gantumur2018` |
| Sobolev calculus and weak solutions | Truncation, chain rule, zero boundary values, Poincaré inequality, absolute continuity on lines, Lipschitz functions; existence and continuity up to the boundary for divergence-form equations with measurable coefficients | Lax-Milgram, maximum principles, Rademacher's theorem | `Kinnunen2026`, `ArendtTerElst2019` |
| Heat equation maximum principles | The weak maximum principle on a bounded cylinder and on the whole space under a growth bound | heat kernel, comparison principles | `Yu2011` |
| Special-function identities and Fourier convergence | Jacobi's triple product, the theta transformation, infinite products, pointwise convergence of Fourier series | theta functions, Poisson summation | `DLMF` |
| Crossing of plane paths | Two paths joining opposite sides of a rectangle meet | Jordan curve theorem, Brouwer fixed point theorem | `Maehara1984` |
| Stokes operator and Helmholtz projection | The Helmholtz decomposition of Bessel potential spaces on bounded Lipschitz domains, the divergence-free Stokes scale, domains of fractional powers of the Stokes operator with equivalent norms; the L^2 commutator estimate of the Laplacian and the Helmholtz projection for no-slip fields on smooth bounded domains, its sharp half-space constant, and the Stokes pressure as a harmonic Neumann solution | Lipschitz domains, complex interpolation, analytic semigroups, divergence equation | `MitreaMonniaux2008`, `LiuLiuPego2007` |
| Extended (Aharonov-Bohm) electrodynamics | Field equations with the scalar S sourced by the extra current I = d_t rho + div j; the energy-momentum tensor, energy and momentum balances and force density with the I A term; gauge waves and media with non-conserved currents | Maxwell equations, wave equation, retarded potentials, conservation laws | `MinottiModanese2023`, `MinottiModanese2021` |
| Fluctuation-induced forces out of thermal equilibrium | Scattering and integral-equation trace formulas for the Casimir force and heat transfer on bodies at different temperatures in an environment; the net force on an isolated body at a temperature other than its environment; numerical values for self-propulsion and self-rotation | fluctuation-dissipation theorem, dyadic Green functions, T-operators, Maxwell stress tensor | `KrugerEmigKardar2011`, `MullerKruger2016`, `Reid2017` |
| Magneto-electric momentum in crossed fields | The conserved pseudo-momentum of a neutral bound system in crossed static fields with its one-loop vacuum contribution and mass renormalization; measurement of the momentum transferred to gases in crossed fields | Abraham and Minkowski force densities, nonrelativistic QED, mass renormalization | `KawkaVanTiggelen2010`, `RikkenVanTiggelen2011` |

## Entries

<!--
Entry format. Copy this shape, uncommented, under a topic heading:

### [HornJohnson2013] Matrix Analysis, 2nd ed.
- **Authors:** Horn, R. A.; Johnson, C. R.
- **Source:** Cambridge University Press (2013). Ch. 7, Thm 7.1.x
- **Kind:** book
- **Used for:** kernel of a PSD sum is the intersection of kernels
- **Mathlib:** `Matrix.PosSemidef` (or: none found, searched 2026-09-04)
- **Ledger:** MD_0001, MD_0002
-->

### [Martens2020] New Insights and Perspectives on the Natural Gradient Method
- **Authors:** Martens, J.
- **Source:** Journal of Machine Learning Research 21(146), 1-76 (2020); arXiv:1412.1193. Secs. 5, 8, 9.2, 10, 11
- **Kind:** paper
- **Used for:** the Fisher as expected score outer product and as negative expected Hessian, and the GGN/Fisher equivalence for exponential-family outputs in natural parameters
- **Mathlib:** `Matrix.PosSemidef`, `Matrix.kroneckerMap`, `Matrix.PosSemidef.kronecker` (Fisher information: none found, searched 2026-09-08)
- **Ledger:** none yet

### [White1982] Maximum Likelihood Estimation of Misspecified Models
- **Authors:** White, H.
- **Source:** Econometrica 50(1), 1-25 (1982). DOI 10.2307/1912526. Thm 2.2, Thm 3.2, Thm 3.3
- **Kind:** paper
- **Used for:** the hypotheses under which the expected Hessian equals minus the expected score outer product, and the sandwich covariance when they differ
- **Mathlib:** `InformationTheory.klDiv`, `ProbabilityTheory.strong_law_ae` (Fisher information: none found, searched 2026-09-08)
- **Ledger:** none yet

### [TishbyPereiraBialek1999] The information bottleneck method
- **Authors:** Tishby, N.; Pereira, F. C.; Bialek, W.
- **Source:** Proc. 37th Allerton Conf. on Communication, Control and Computing (1999), 368-377; arXiv:physics/0004057. Sec. 3.1 Eq. (15), Thm 4, Thm 5, Sec. 3.4
- **Kind:** paper
- **Used for:** the optimal rate-penalized soft assignment is Gibbs in an emergent KL distortion
- **Mathlib:** `InformationTheory.klDiv` (mutual information: none found, searched 2026-09-08)
- **Ledger:** none yet

### [WuFischer2020] Phase Transitions for the Information Bottleneck in Representation Learning
- **Authors:** Wu, T.; Fischer, I.
- **Source:** ICLR 2020, arXiv:2001.01878. Def. 3, Lemma 0.1, Lemma 0.2, Thm 1, Thm 2
- **Kind:** paper
- **Used for:** the second-variation condition locating the beta at which the IB-optimal representation changes qualitatively
- **Mathlib:** `InformationTheory.klDiv`, `isLocalMin_of_deriv_deriv_pos` (mutual information: none found, searched 2026-09-08)
- **Ledger:** none yet

### [StrouseSchwab2017] The Deterministic Information Bottleneck
- **Authors:** Strouse, D. J.; Schwab, D. J.
- **Source:** Neural Computation 29(6), 1611-1630 (2017); arXiv:1604.00268. Sections 2-4, eqs. (7), (10), (12), (17)-(24)
- **Kind:** paper
- **Used for:** entropy-compression bottleneck objective whose optimal encoder is a deterministic hard assignment
- **Mathlib:** `InformationTheory.klDiv`, `Real.binEntropy`, `List.argmax` (discrete entropy and mutual information: none found, searched 2026-09-08)
- **Ledger:** none yet

### [RoseGurewitzFox1990] Statistical mechanics and phase transitions in clustering
- **Authors:** Rose, K.; Gurewitz, E.; Fox, G. C.
- **Source:** Phys. Rev. Lett. 65(8), 945-948 (1990). DOI 10.1103/PhysRevLett.65.945. Full text not open; result as restated in [Rose1998] Thm 1 and in Rose, K. (1991), PhD thesis, Caltech, DOI 10.7907/8N1R-3G60, Sec. 3.4
- **Kind:** paper
- **Used for:** critical temperature at which a cluster splits under deterministic annealing
- **Mathlib:** none found, searched 2026-09-08
- **Ledger:** none yet

### [Rose1998] Deterministic annealing for clustering, compression, classification, regression, and related optimization problems
- **Authors:** Rose, K.
- **Source:** Proc. IEEE 86(11), 2210-2239 (1998). Sec. II-A Thm 1 (p. 2216), eqs (16)-(22); Sec. III eqs (56)-(64). https://scl.ece.ucsb.edu/sites/default/files/publications/b98_2_0.pdf
- **Kind:** paper
- **Used for:** critical temperature of a cluster split under squared-error distortion, T_c = 2 lambda_max
- **Mathlib:** `Matrix.IsHermitian`, `Matrix.IsHermitian.eigenvalues`, `Matrix.det`, `LinearMap.IsSymmetric.hasEigenvalue_iSup_of_finiteDimensional` (v4.33.1, searched 2026-09-08)
- **Ledger:** none yet

### [GoldtSeifert2017] Stochastic thermodynamics of learning
- **Authors:** Goldt, S.; Seifert, U.
- **Source:** Phys. Rev. Lett. 118, 010601 (2017), DOI 10.1103/PhysRevLett.118.010601; arXiv:1611.09428. Eqs. (10), (11), (16)
- **Kind:** paper
- **Used for:** information acquired by a learner is bounded by its total entropy production, giving a learning efficiency at most one
- **Mathlib:** `Real.negMulLog`, `InformationTheory.klDiv`, `InformationTheory.klDiv_eq_zero_iff`, `InformationTheory.klDiv_map_le` (v4.33.1; entropy and mutual information: none found, searched 2026-09-08)
- **Ledger:** none yet

### [EspositoVanDenBroeck2011] Second law and Landauer principle far from equilibrium
- **Authors:** Esposito, M.; Van den Broeck, C.
- **Source:** EPL (Europhysics Letters) 95, 40004 (2011). DOI 10.1209/0295-5075/95/40004; arXiv:1104.5165. Eqs. (2), (10), (11), (12), (15), (17)
- **Kind:** paper
- **Used for:** work bound between nonequilibrium states as relative entropy to the reference Gibbs state
- **Mathlib:** `InformationTheory.klDiv`, `InformationTheory.klDiv_eq_zero_iff`, `InformationTheory.integral_llr_add_sub_measure_univ_nonneg`
- **Ledger:** none yet

### [ParrondoHorowitzSagawa2015] Thermodynamics of information
- **Authors:** Parrondo, J. M. R.; Horowitz, J. M.; Sagawa, T.
- **Source:** Nature Physics 11, 131-139 (2015). DOI 10.1038/nphys3230. Full text not open; survey pointer only
- **Kind:** paper
- **Used for:** review of stochastic-thermodynamic information bounds; locating primary sources
- **Mathlib:** none found, searched 2026-09-08
- **Ledger:** none yet

### [DeLiberatoUeda2011] Carnot's theorem for nonthermal stationary reservoirs
- **Authors:** De Liberato, S.; Ueda, M.
- **Source:** Phys. Rev. E 84, 051122 (2011), DOI 10.1103/PhysRevE.84.051122; arXiv:1007.0335. Eq. (21) to (24)
- **Kind:** paper
- **Used for:** effective temperature of a non-Gibbs stationary state, and the Carnot bound in its extreme effective temperatures
- **Mathlib:** `ProbabilityTheory.Kernel.IsReversible` (v4.33.1); thermodynamic content: none found, searched 2026-09-08
- **Ledger:** none yet

### [IsraeliGoldenfeld2006] Coarse-graining of cellular automata, emergence, and the predictability of complex systems
- **Authors:** Israeli, N.; Goldenfeld, N.
- **Source:** Phys. Rev. E 73(2), 026203 (2006), 17 pp. DOI 10.1103/PhysRevE.73.026203; arXiv:nlin/0508033. Sec. III Eqs. (1)-(2); Sec. III A Eqs. (3)-(6); Sec. III B Eq. (11); Sec. IV A, Fig. 1; Sec. IV B 2, Figs. 3-4; Sec. IV B 4, Fig. 6; Sec. IV B 5 Eq. (24); Sec. V Eqs. (26)-(37); Sec. VI. Author copy: https://guava.physics.ucsd.edu/~nigel/REPRINTS/2006/Israeli%20Coarse-graining%20of%20cellular%20automata%20PRE%202006%20(PDF).pdf
- **Kind:** paper
- **Used for:** the exact commuting condition for a blockwise projection of a cellular automaton, and the non-uniqueness question: printed instances of one rule with two distinct exact coarse-grainings at different block sizes
- **Mathlib:** `Function.Semiconj`, `Function.Semiconj.iterate_right`, `Function.Semiconj.trans`, `Function.iterate_mul` (v4.33.1); cellular automata: none found, searched 2026-09-30
- **Ledger:** none yet

### [IsraeliGoldenfeld2004] Computational Irreducibility and the Predictability of Complex Physical Systems
- **Authors:** Israeli, N.; Goldenfeld, N.
- **Source:** Phys. Rev. Lett. 92(7), 074105 (2004), 4 pp. DOI 10.1103/PhysRevLett.92.074105; arXiv:nlin/0309047. Eqs. (1)-(5); Figs. 1-2; ref. [20]. Author copy: https://guava.physics.ucsd.edu/~nigel/REPRINTS/2004/Israeli%20Computational%20Irreducibility%20and%20Predictability%20PRL%202004.pdf
- **Kind:** paper
- **Used for:** the letter preceding [IsraeliGoldenfeld2006]: the commuting-projection condition and the survey of the elementary rules; supporting source for the non-uniqueness question on coarse-grainings of one micro rule
- **Mathlib:** `Function.Semiconj`, `Function.Semiconj.iterate_right`, `Function.iterate_mul` (v4.33.1); cellular automata: none found, searched 2026-09-30
- **Ledger:** none yet

### [Langen2015] Experimental observation of a generalized Gibbs ensemble
- **Authors:** Langen, T.; Erne, S.; Geiger, R.; Rauer, B.; Schweigler, T.; Kuhnert, M.; Rohringer, W.; Mazets, I. E.; Gasenzer, T.; Schmiedmayer, J.
- **Source:** Science 348(6231), 207-211 (2015). DOI 10.1126/science.1257026. Read as arXiv:1411.7185v1: Eq. (1); Figs. 2-4; Supp. Eqs. (6), (9), (10), (13), (14)
- **Kind:** paper
- **Used for:** experimental generalized Gibbs ensemble over the mode occupations of a quadratic model in a split one-dimensional Bose gas, where a single temperature fails for one preparation; bears on the non-uniqueness question without addressing the choice of conserved set
- **Mathlib:** `InformationTheory.klDiv`, `InformationTheory.klDiv_map_le` (v4.33.1); generalized Gibbs ensembles: none found, searched 2026-09-30
- **Ledger:** none yet

### [Rigol2007] Relaxation in a Completely Integrable Many-Body Quantum System: An Ab Initio Study of the Dynamics of the Highly Excited States of 1D Lattice Hard-Core Bosons
- **Authors:** Rigol, M.; Dunjko, V.; Yurovsky, V.; Olshanii, M.
- **Source:** Phys. Rev. Lett. 98(5), 050405 (2007). DOI 10.1103/PhysRevLett.98.050405. Read as arXiv:cond-mat/0604476v2: Eqs. (1)-(2), (6), (8); Figs. 1-2
- **Kind:** paper
- **Used for:** the generalized Gibbs ensemble conjectured as the maximum-entropy state under the full set of integrals of motion and tested numerically; supporting source for the non-uniqueness question
- **Mathlib:** `InformationTheory.klDiv`, `InformationTheory.integral_llr_add_sub_measure_univ_nonneg`, `Real.negMulLog` (v4.33.1); generalized Gibbs ensembles: none found, searched 2026-09-30
- **Ledger:** none yet

### [Kinoshita2006] A quantum Newton's cradle
- **Authors:** Kinoshita, T.; Wenger, T.; Weiss, D. S.
- **Source:** Nature 440(7086), 900-903 (2006). DOI 10.1038/nature04693; PMID 16612376. Full text not open, checked 2026-09-30; abstract only
- **Kind:** paper
- **Used for:** citation pointer for one-dimensional Bose gases that do not noticeably equilibrate; supporting pointer for the non-uniqueness question, never a statement source
- **Mathlib:** none found, searched 2026-09-30
- **Ledger:** none yet

### [Hairer1999] Numerical Geometric Integration
- **Authors:** Hairer, E.
- **Source:** Lecture notes, Université de Genève, March 1999 (winter semester 1998/99), 93 pp. Sec. IV.3 Lemma 3.3 (p. 57), Thm 3.4, Thm 3.5; Sec. IV.2 Thm 2.4; Sec. III.3 Thm 3.2. Copy read: https://www.math.mcgill.ca/gantumur/docs/down/Hairer9899.pdf (not linked from www.unige.ch/~hairer/polycop.html, checked 2026-10-17)
- **Kind:** notes
- **Used for:** the derivative of a Runge-Kutta solution with respect to its initial value equals the same method applied to the variational equation
- **Mathlib:** `HasFDerivAt.comp`, `IsPicardLindelof`, `ODE_solution_unique` (v4.33.1; Runge-Kutta methods and the variational equation: none found, searched 2026-10-17)
- **Ledger:** none yet

### [BiswasManickaHoelLevin2021] Gene regulatory networks exhibit several kinds of memory: quantification of memory in biological and random transcriptional networks
- **Authors:** Biswas, S.; Manicka, S.; Hoel, E.; Levin, M.
- **Source:** iScience 24(3), 102131 (2021). DOI 10.1016/j.isci.2021.102131; PMC7970124. Results (memory prerequisites, Figs. 2-4; minimal networks, Fig. 5; prevalence, Figs. 6-9); Discussion; Limitations. Supplement Document S1 (Transparent methods) not read, unreachable 2026-10-25
- **Kind:** paper
- **Used for:** empirical survey of memory types, associative memory included, in Boolean gene regulatory networks against configuration models and random Boolean networks
- **Mathlib:** `Function.IsFixedPt`; Boolean networks: none found, searched 2026-10-25
- **Ledger:** none yet

### [BiswasClawsonLevin2022] Learning in transcriptional network models: computational discovery of pathway-level memory and effective interventions
- **Authors:** Biswas, S.; Clawson, W.; Levin, M.
- **Source:** International Journal of Molecular Sciences 24(1), 285 (published online December 2022). DOI 10.3390/ijms24010285; PMC9820177. Secs. 2.1-2.8 (Figs. 2-4, 7-11), 4.1-4.6
- **Kind:** paper
- **Used for:** empirical survey of memory types, associative memory included, and of habituation and sensitization, in ODE pathway models from BioModels against random gene-circuit ODEs
- **Mathlib:** `IsPicardLindelof`, `ODE_solution_unique`; input-driven attractor dynamics: none found, searched 2026-10-25
- **Ledger:** none yet

### [EmmonsBell2019] Regenerative Adaptation to Electrochemical Perturbation in Planaria: A Molecular Analysis of Physiological Plasticity
- **Authors:** Emmons-Bell, M.; Durant, F.; Tung, A.; Pietak, A.; Miller, K.; Kane, A.; Martyniuk, C. J.; Davidian, D.; Morokuma, J.; Levin, M.
- **Source:** iScience 22, 147-165 (2019). DOI 10.1016/j.isci.2019.11.014; PMC6881696; PMID 31765995. Results 2.1-2.7 (Fig. 1, Fig. 2, Tables 2-4); Discussion; Limitations of the Study. Supplement Document S1 (Transparent Methods) and Tables S1, S5 not read, unreachable 2026-10-25
- **Kind:** paper
- **Used for:** time course, reversal and transcriptional profile of planarian head regeneration under a potassium-channel blocker
- **Mathlib:** none found, searched 2026-10-25
- **Ledger:** none yet

### [SandersVerhulstMurdock2007] Averaging Methods in Nonlinear Dynamical Systems, 2nd ed.
- **Authors:** Sanders, J. A.; Verhulst, F.; Murdock, J.
- **Source:** Springer, New York (2007), Applied Mathematical Sciences 59. DOI 10.1007/978-0-387-48918-6. Def. 1.4.9; Assumption 7.8.1; Lemmas 7.8.2, 7.8.3, Thm 7.8.4; Lemmas 7.10.1, 7.10.2, Thm 7.10.4; Sec. 5.8; App. C.2. Copy read: authors' manuscript dated June 15, 2007, https://www.cs.vu.nl/~jansa/ftp/BK0/book.pdf
- **Kind:** book
- **Used for:** first-order averaging over one fast angle with angle-dependent frequency, O(epsilon) on the time scale 1/epsilon
- **Mathlib:** `gronwallBound`, `dist_le_of_approx_trajectories_ODE` (v4.33.1); averaging and limit cycles: none found, searched 2026-10-25
- **Ledger:** none yet

### [RinkVoWechselberger2025] A coordinate-independent Pontryagin-Rodygin theorem for slow-fast averaging
- **Authors:** Rink, B.; Vo, T.; Wechselberger, M.
- **Source:** Quarterly of Applied Mathematics 84(2), 285-324 (online December 2025). DOI 10.1090/qam/1735. Read as arXiv:2509.06589v1: Assumptions 2.1, 2.2, 2.5; Thm 2.6; Thm 4.1; Def. 4.3, Cor. 4.4; Sec. 3.3 Step 1; Sec. 4.1
- **Kind:** paper
- **Used for:** averaged slow drift along a normally hyperbolic manifold of periodic orbits, O(epsilon) on the time scale 1/epsilon
- **Mathlib:** `dist_le_of_approx_trajectories_ODE` (v4.33.1); normally hyperbolic manifolds, Floquet theory, averaging: none found, searched 2026-10-25
- **Ledger:** none yet

### [Kruzhkov1970] First order quasilinear equations in several independent variables
- **Authors:** Kruzhkov, S. N.
- **Source:** Mat. Sb. 81(123):2, 228-255 (1970); English translation Math. USSR-Sbornik 10:2, 217-243 (1970). DOI 10.1070/SM1970v010n02ABEH002156. §2 Def. 1 (2.1), (2.2); §3 Thm 1 (3.1), (3.15), Thm 2; §4 conditions 1)-4), (4.6), (4.22), Thm 4, Thm 5; §5 remark 4°. Copy read: the English translation, https://www.mathnet.ru/eng/sm3372
- **Kind:** paper
- **Used for:** existence, uniqueness and L^1 stability of bounded entropy solutions of a scalar conservation law, existence obtained as the vanishing-viscosity limit
- **Mathlib:** `MeasureTheory.tendsto_integral_of_dominated_convergence` (v4.33.1); entropy solutions, conservation laws, vanishing viscosity: none found, searched 2026-11-03
- **Ledger:** none yet

### [Kuznetsov1976] Accuracy of some approximate methods for computing the weak solutions of a first-order quasi-linear equation
- **Authors:** Kuznetsov, N. N.
- **Source:** Zh. Vychisl. Mat. Mat. Fiz. 16:6, 1489-1502 (1976); English translation USSR Comput. Math. Math. Phys. 16:6, 105-119 (1976). DOI 10.1016/0041-5553(76)90046-X. §1 (2), (3), (7); §2 Lemma 2 (9), Thm 3 (11). Copy read: the Russian original, https://www.mathnet.ru/eng/zvmmf6040; the English translation not read
- **Kind:** paper
- **Used for:** L^1 error of the vanishing-viscosity approximation of a scalar conservation law, of order the square root of viscosity times time, times the total variation of the data
- **Mathlib:** `eVariationOn`, `BoundedVariationOn` (v4.33.1); entropy solutions and their error estimates: none found, searched 2026-11-03
- **Ledger:** none yet

### [MasseiRobol2021] Rational Krylov for Stieltjes matrix functions: convergence and pole selection
- **Authors:** Massei, S.; Robol, L.
- **Source:** BIT Numerical Mathematics 61(1), 237-273 (2021). DOI 10.1007/s10543-020-00826-z. Def. 2.2 (2.3); (3.1); Thm 3.4 (3.2) and its proof; Thm 3.6 proof; Def. 3.8; Lemma 3.9; Thm 3.10; Lemma 3.12 (3.6); Cor. 3.14 (3.7); Cor. 3.18 (3.10); Lemma 4.7; §5. Copy read: arXiv:1908.02032v4, https://arxiv.org/abs/1908.02032v4
- **Kind:** paper
- **Used for:** uniform rational approximation of the resolvent kernel with fixed real poles on a real interval, and geometric-rate pole choices for Cauchy-Stieltjes functions
- **Mathlib:** `MeasureTheory.resolventTransform` (v4.33.1); Zolotarev problems, skeleton approximation, rational Krylov: none found, searched 2026-11-11
- **Ledger:** none yet

### [BeckermannTownsend2019] Bounds on the singular values of matrices with displacement structure
- **Authors:** Beckermann, B.; Townsend, A.
- **Source:** SIAM Review 61(2), 319-344 (2019). DOI 10.1137/19M1244433. Revised reprint of SIAM J. Matrix Anal. Appl. 38(4), 1227-1248 (2017), DOI 10.1137/16M1096426. §1 (1.4), (1.5); Thm 2.1; Cor 2.2; §3.1 (3.2), Thm 3.1, Cor 3.2, Thm 3.3; §3.2 (3.7), (3.8); §3.3; Cor 4.2; Remark 4.3 (4.7); Lemma 5.2. Copy read: the SIAM Review text, https://par.nsf.gov/servlets/purl/10101032, and arXiv:1609.09494v1
- **Kind:** paper
- **Used for:** explicit upper bounds on Zolotarev numbers of two disjoint real intervals, and the bound of singular values of displacement-structured matrices by Zolotarev numbers
- **Mathlib:** Zolotarev numbers, Grötzsch ring function, complete elliptic integrals: none found, searched 2026-11-11
- **Ledger:** none yet

### [AcostaDuranMuschietti2006] Solutions of the divergence operator on John domains
- **Authors:** Acosta, G.; Durán, R. G.; Muschietti, M. A.
- **Source:** Advances in Mathematics 206(2), 373-401 (2006). DOI 10.1016/j.aim.2005.09.004. Def. 2.1; Lemma 2.1; Cor. 3.1; Lemma 3.3 (3.7); Thm 4.1 (4.25); Thm 4.2; §1 pp. 375-376. Copy read: https://sedici.unlp.edu.ar/handle/10915/83153
- **Kind:** paper
- **Used for:** the divergence maps W_0^{1,p} onto the mean-zero L^p functions on a bounded John domain, 1 < p < ∞, with a bounded right inverse
- **Mathlib:** `TemperedDistribution.MemSobolev` (v4.33.1); Sobolev spaces on domains, John domains, Bogovskii operator: none found, searched 2026-11-12
- **Ledger:** none yet

### [LopezGarcia2014] A decomposition technique for integrable functions with applications to the divergence problem
- **Authors:** López García, F.
- **Source:** J. Math. Anal. Appl. 418(1), 79-99 (2014); DOI not confirmed. §2 definition of (div)_p and (1.1); §3.1 conditions (a), (b); (3.4)-(3.6); Lemma 3.1; Thm 3.1 (3.7), (3.8); §3.3 conditions (c)-(f); Thm 3.2 (3.9); Cor 3.1; Thm 4.1; p. 14 (5.19). Copy read: arXiv:1308.4346v1, https://arxiv.org/abs/1308.4346 (numbering of v1; journal version not compared)
- **Kind:** paper
- **Used for:** the divergence problem on a bounded domain covered by a tree-indexed family of subdomains on which it is uniformly solvable, with an explicit constant
- **Mathlib:** `PartitionOfUnity`, `SmoothPartitionOfUnity` (rev 0df444a); divergence problem, Sobolev spaces on domains, Marcinkiewicz interpolation: none found, searched 2026-11-12
- **Ledger:** none yet

### [MagnaniniPoggesi2024] Quantitative symmetry in a mixed Serrin-type problem for a constrained torsional rigidity
- **Authors:** Magnanini, R.; Poggesi, G.
- **Source:** Calc. Var. Partial Differential Equations 63 (2024), Paper No. 23. DOI 10.1007/s00526-023-02629-w. §3 (3.1); Remark 3.3; §4.3 (4.14), (4.15); App. A.1: definition of b-John domain, Lemmas A.1, A.2, A.3. Copy read: arXiv:2210.10288v2, https://arxiv.org/html/2210.10288v2
- **Kind:** paper
- **Used for:** a bounded domain with the uniform interior cone condition is a b-John domain, with a bound on b
- **Mathlib:** John domains, uniform interior cone condition: none found, searched 2026-11-12
- **Ledger:** none yet

### [Kato1976] Perturbation Theory for Linear Operators, 2nd ed.
- **Authors:** Kato, T.
- **Source:** Springer (1976), Grundlehren der mathematischen Wissenschaften 132; reprinted in Classics in Mathematics (1995), DOI 10.1007/978-3-642-66282-9. Ch. II §1 Thm 1.8; Ch. VI §2 Thms 2.1, 2.6. Ch. VI §2 Thms 2.1 and 2.6 read on pp. 322-323 of the reprint, 2026-11-12 (2.1 is the m-sectorial statement, 2.6 the self-adjoint case); Ch. II Thm 1.8 as cited in the ledger's proofs, unverified
- **Kind:** book
- **Used for:** the self-adjoint operator of a closed semibounded form, self-adjointness under a relatively bounded perturbation, and analytic continuation of a simple eigenvalue with its eigenvectors
- **Mathlib:** `IsCoercive.continuousLinearEquivOfBilin` (v4.33.1); closed unbounded forms, unbounded self-adjoint operators, relatively bounded perturbation: none found, searched 2026-11-12
- **Ledger:** none yet

### [ReedSimon1980] Methods of Modern Mathematical Physics I: Functional Analysis, revised and enlarged ed.
- **Authors:** Reed, M.; Simon, B.
- **Source:** Academic Press (1980), ISBN 0-12-585050-6. Thm II.10; Thm VIII.15. Full text not read, checked 2026-11-12; theorem numbers as cited in the ledger's proofs, which name no edition, unverified
- **Kind:** book
- **Used for:** the self-adjoint operator of a closed semibounded form, and the orthonormal basis of a tensor product of L^2 spaces
- **Mathlib:** `HilbertBasis` (v4.33.1); quadratic forms of unbounded operators, Hilbert tensor products: none found, searched 2026-11-12
- **Ledger:** none yet

### [ReedSimon1978] Methods of Modern Mathematical Physics IV: Analysis of Operators
- **Authors:** Reed, M.; Simon, B.
- **Source:** Academic Press, New York (1978), ISBN 0-12-585004-2. Sec. XIII.1; Thm XIII.64. Full text not read, checked 2026-11-12; numbers as cited in the ledger's proofs, unverified
- **Kind:** book
- **Used for:** the min-max principle and the eigenvalue shift under a bounded symmetric perturbation; the orthonormal eigenbasis of a self-adjoint operator with compact resolvent
- **Mathlib:** `IsCompactOperator`, `IsSelfAdjoint.hasEigenvector_of_isMaxOn` (v4.33.1); compact resolvent, min-max for unbounded operators: none found, searched 2026-11-12
- **Ledger:** none yet

### [BakerGravesMorris1996] Padé Approximants, 2nd ed.
- **Authors:** Baker, G. A., Jr.; Graves-Morris, P.
- **Source:** Cambridge University Press (1996), Encyclopedia of Mathematics and its Applications 59. DOI 10.1017/CBO9780511530074. No section pointer: full text not read, checked 2026-11-12
- **Kind:** book
- **Used for:** background on the geometric convergence rate of Padé approximants to Stieltjes series
- **Mathlib:** Padé approximants: none found, searched 2026-11-12
- **Ledger:** none yet

### [GoldenPapanicolaou1983] Bounds for effective parameters of heterogeneous media by analytic continuation
- **Authors:** Golden, K.; Papanicolaou, G.
- **Source:** Communications in Mathematical Physics 90(4), 473-491 (1983). DOI 10.1007/BF01216179. Sec. 2 (2.1), (2.2); Sec. 4 Representation Theorem (4.11), (4.12); Sec. 5 (5.5), (5.9), (5.17); Sec. 6 (6.1)-(6.12). Copy read: https://www2.math.utah.edu/~golden/docs/publications/Golden_Papanicolaou_CMP_1983.pdf
- **Kind:** paper
- **Used for:** the effective coefficient of a two-component random medium as a Stieltjes transform of a positive measure on [0, 1], and its range of values over measures with prescribed moments, bounded by circular arcs
- **Mathlib:** `MeasureTheory.resolventTransform`, `MeasureTheory.analyticOn_resolventTransform` (v4.33.1); moment spaces and their extreme points: none found, searched 2026-11-12
- **Ledger:** none yet

### [Milton1981] Bounds on the complex permittivity of a two-component composite material
- **Authors:** Milton, G. W.
- **Source:** Journal of Applied Physics 52(8), 5286-5293 (1981). DOI 10.1063/1.329385. Full text not open, checked 2026-11-12; metadata only
- **Kind:** paper
- **Used for:** citation pointer for complex-plane bounds on the permittivity of a two-component composite; never a statement source
- **Mathlib:** none found, searched 2026-11-12
- **Ledger:** none yet

### [Teschl2012] Ordinary Differential Equations and Dynamical Systems
- **Authors:** Teschl, G.
- **Source:** American Mathematical Society (2012), Graduate Studies in Mathematics 140, DOI 10.1090/gsm/140. Ch. 5: (5.45), (5.55); Thm 5.11 (p. 160); Lemma 5.12 (p. 162); Thm 5.17 (p. 169). Copy read: author's preliminary version, https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf, 2026-11-13; numbers and pages from that copy, not checked against the print
- **Kind:** book
- **Used for:** the eigenvalues of a regular Sturm-Liouville problem with separated boundary conditions are simple, bounded below, strictly ordered and accumulate only at infinity
- **Mathlib:** Sturm-Liouville problems: none found, searched 2026-11-13
- **Ledger:** none yet

### [GuerraOrriols2026] Lecture notes on Elliptic Partial Differential Equations
- **Authors:** Guerra, A.; Orriols, G.
- **Source:** University of Cambridge lecture notes, dated March 27, 2026. (3.1) p. 15; Def 3.10 p. 18; Thm 3.11 p. 18; Thm 3.12 p. 19; Prop 1.7 p. 4. Copy read: https://www.dpmms.cam.ac.uk/~adblg2/EllipticPDELent2026.pdf, 2026-11-13
- **Kind:** notes
- **Used for:** the Hopf boundary point lemma and the strong maximum principle for elliptic operators with bounded first-order coefficients and no zeroth-order term
- **Mathlib:** `InnerProductSpace.HarmonicOnNhd`, `InnerProductSpace.HarmonicOnNhd.circleAverage_eq` (rev 0df444a3); elliptic maximum principles, Hopf lemma: none found, searched 2026-11-13
- **Ledger:** none yet

### [Viaclovsky2004] 18.156 Differential Analysis, lecture notes
- **Authors:** Viaclovsky, J. (Lectures 0-11 typed by Wang, Z., per the course page)
- **Source:** MIT OpenCourseWare, Spring 2004. Lec 0 Def 1 p. 4; Lec 1 Thm 1 p. 1; Lec 2 Thm 2 and Cor 2 p. 4; Lec 8 Prop 1 p. 1; Lec 9 Prop 1 p. 1. Copies read 2026-11-13: https://ocw.mit.edu/courses/18-156-differential-analysis-spring-2004/62906408ea3a1fde43dee67b2c5ee0d0_lec0.pdf, .../2d5342d2f35b2d991e8a284c5ab1e325_lec1.pdf, .../7bc7bb25dccb29a54eff57f0ac7cfcfd_lec2.pdf, .../40da295b182c40f92fe445a35e6f7e31_lec8.pdf, .../07af62163ffad3b8133c3a356965aace_lec9.pdf
- **Kind:** notes
- **Used for:** C^2 regularity of the Newtonian potential of a bounded locally Hölder density, and harmonicity of a continuous function with the mean value property
- **Mathlib:** `InnerProductSpace.HarmonicOnNhd.circleAverage_eq` (rev 0df444a3, forward direction only); converse mean value property, Newtonian potential: none found, searched 2026-11-13
- **Ledger:** none yet

### [Gantumur2018] Perron's method
- **Authors:** Gantumur, T.
- **Source:** McGill University lecture notes, dated September 27, 2018. (18)-(23) pp. 6-7; Thm 8 p. 7; Def 9, Thm 12, Thm 13 p. 8. Copy read: https://www.math.mcgill.ca/gantumur/math580f18/perronnotes.pdf, 2026-12-22 (pp. 1-8)
- **Kind:** notes
- **Used for:** the Perron solution of the Dirichlet problem for bounded boundary data, with its boundary values at regular points of continuity
- **Mathlib:** not searched
- **Ledger:** none yet

### [Kinnunen2026] Sobolev Spaces
- **Authors:** Kinnunen, J.
- **Source:** Aalto University lecture notes (2026). Lemma 1.18 p. 14; Thm 1.19 p. 17; Thm 1.21 p. 19; Rem 1.24, Thm 1.25 p. 22; Lemma 1.27 p. 23; Lemma 2.1 p. 26; Thm 2.3 p. 29; Rem 2.7 pp. 35-36; Thm 2.34, Thm 2.36 p. 55; Cor 3.7 p. 67; Thm 3.10 p. 68; Thm 3.31 p. 79; Cor 3.32 p. 81. Copy read: https://math.aalto.fi/~jkkinnun/files/sobolev_spaces.pdf, 2026-12-22
- **Kind:** notes
- **Used for:** truncation, chain rule, compact support and the Poincaré inequality in first-order Sobolev spaces with zero boundary values
- **Mathlib:** `LipschitzWith.ae_differentiableAt`, `AbsolutelyContinuousOnInterval.integral_deriv_eq_sub` (rev fc4f59e5)
- **Ledger:** none yet

### [ArendtTerElst2019] The Dirichlet problem without the maximum principle
- **Authors:** Arendt, W.; ter Elst, A. F. M.
- **Source:** Ann. Inst. Fourier 69(2), 763-782 (2019). DOI 10.5802/aif.3257. arXiv numbering: Thm 1.1 p. 3; Lemma 2.1 p. 4; Prop 2.9 p. 9; Thm 2.13 p. 11. Copy read: arXiv:1803.07357v1, 2026-12-22 (pp. 1-7, 9-12); journal numbering not compared
- **Kind:** paper
- **Used for:** existence, uniqueness and continuity up to the boundary of the weak solution of a divergence-form Dirichlet problem with bounded measurable coefficients
- **Mathlib:** `IsCoercive.continuousLinearEquivOfBilin` (rev fc4f59e5, Lax-Milgram only)
- **Ledger:** none yet

### [Yu2011] Heat Equation: Maximum Principles
- **Authors:** Yu, X. (name from the host path; the PDF has no author line)
- **Source:** University of Alberta, MATH 527 lecture notes, November 9, 2011. Thm 3 p. 1; Thm 5 p. 2. Copy read: https://www.math.ualberta.ca/~xinweiyu/527.1.11f/lec16.pdf, 2026-12-22 (pp. 1-3)
- **Kind:** notes
- **Used for:** the weak maximum principle for the heat equation on a bounded cylinder
- **Mathlib:** none found, searched 2026-12-22
- **Ledger:** none yet

### [DLMF] NIST Digital Library of Mathematical Functions
- **Authors:** National Institute of Standards and Technology
- **Source:** https://dlmf.nist.gov/. (1.8.1), (1.8.2), (1.8.11), (1.8.16); (4.36.2); §20.1; (20.2.3); (20.5.3), (20.5.9); (20.13.4). Read 2026-12-22 through a transcribing web fetch
- **Kind:** book
- **Used for:** Jacobi's triple product, the theta transformation, the infinite product for cosh, and pointwise convergence of Fourier series
- **Mathlib:** `jacobiTheta₂_functional_equation` (rev fc4f59e5); triple product: none found, searched 2026-12-22
- **Ledger:** none yet

### [Maehara1984] The Jordan curve theorem via the Brouwer fixed point theorem
- **Authors:** Maehara, R.
- **Source:** Amer. Math. Monthly 91(10), 641-643 (1984). Lemma 2 p. 642. Copy read: https://webhomes.maths.ed.ac.uk/~v1ranick/jordan/maehara.pdf, 2026-12-22
- **Kind:** paper
- **Used for:** two continuous paths joining opposite sides of a rectangle meet
- **Mathlib:** not searched
- **Ledger:** none yet

### [MitreaMonniaux2008] The regularity of the Stokes operator and the Fujita-Kato approach to the Navier-Stokes initial value problem in Lipschitz domains
- **Authors:** Mitrea, M.; Monniaux, S.
- **Source:** J. Funct. Anal. 254, 1522-1574 (2008). DOI 10.1016/j.jfa.2007.11.021. (2.1)-(2.5) pp. 1528-1529; (2.14) p. 1529; Prop 2.10 (2.88) p. 1539; Cor 2.11 (2.91) p. 1540; Prop 2.16 (2.115)-(2.120) p. 1543; Remark 3 p. 1544; (4.35)-(4.38) p. 1550; Def 4.6, Thm 4.7 p. 1552; Thm 5.1 p. 1555; Cor 5.2 (5.7), (5.8) p. 1556. Copy read: https://www.i2m.univ-amu.fr/perso/sylvie.monniaux/_media/publis:2008jfa.pdf, 2026-11-22 (pp. 1522-1559)
- **Kind:** paper
- **Used for:** the Helmholtz decomposition of L^p_s on bounded Lipschitz domains, and the domains of fractional powers of the Stokes operator for exponents in [0, 1]
- **Mathlib:** `TemperedDistribution.MemSobolev` (rev 0df444a3); potential spaces on domains, Stokes operator, fractional powers of unbounded operators: none found, searched 2026-11-22
- **Ledger:** none yet

### [LiuLiuPego2007] Stability and convergence of efficient Navier-Stokes solvers via a commutator estimate
- **Authors:** Liu, J.-G.; Liu, J.; Pego, R. L.
- **Source:** Comm. Pure Appl. Math. 60(10), 1443-1487 (2007). DOI 10.1002/cpa.20178. Preprint numbering: (7) p. 3; Lemma 1 p. 4; Thm 1 (15), (16), (17) p. 5; Sec. 2.1 (19)-(25) pp. 6-7; (50) p. 13; Thm 7 p. 36. Copy read: preprint (revised February 2006), https://www.math.cmu.edu/users/bobpego/preprints/LLP-preprint.pdf, 2026-11-22; journal text not read, numbering not compared
- **Kind:** paper
- **Used for:** the L^2 bound on the commutator of the Laplacian and the Helmholtz projection for fields in H^2 ∩ H^1_0 on a bounded connected C^3 domain, and the Stokes pressure as a harmonic Neumann solution
- **Mathlib:** `InnerProductSpace.HarmonicOnNhd` (rev 0df444a3); Helmholtz projection, Stokes pressure: none found, searched 2026-11-22
- **Ledger:** none yet

### [MinottiModanese2021] Quantum uncertainty and energy flux in extended electrodynamics
- **Authors:** Minotti, F.; Modanese, G.
- **Source:** Quantum Reports 3(4), 703-723 (2021), https://www.mdpi.com/2624-960X/3/4/44. arXiv numbering: (1) p. 1; (23)-(28) pp. 10-11; (33)-(35) pp. 15-16; (36)-(39) pp. 17-18; (42) p. 22. Copy read: arXiv:2108.07162v1, 2026-12-03; journal text not read, numbering not compared
- **Kind:** paper
- **Used for:** the energy-momentum tensor, energy and momentum balances and force density of extended (Aharonov-Bohm) electrodynamics
- **Mathlib:** Maxwell equations, d'Alembert operator: none found, searched 2026-12-03 (rev 0df444a3)
- **Ledger:** none yet

### [MinottiModanese2023] Gauge waves generation and detection in Aharonov-Bohm electrodynamics
- **Authors:** Minotti, F.; Modanese, G.
- **Source:** Eur. Phys. J. C 83, 1086 (2023). DOI 10.1140/epjc/s10052-023-12274-4. arXiv numbering: (1)-(5) p. 2; Tab. I p. 4; (6)-(8) p. 4; (9) p. 5; (21a)-(22) p. 10; (27)-(28) p. 13; (39a)-(39e) p. 18; (50) p. 27. Copy read: arXiv:2310.13968v1, 2026-12-03; journal text not read, numbering not compared
- **Kind:** paper
- **Used for:** the field equations of extended (Aharonov-Bohm) electrodynamics with the scalar S and the extra current I, and the force density on matter
- **Mathlib:** Maxwell equations, d'Alembert operator: none found, searched 2026-12-03 (rev 0df444a3); `InnerProductSpace.laplacianWithin` (rev 0df444a3)
- **Ledger:** none yet

### [KrugerEmigKardar2011] Non-equilibrium electromagnetic fluctuations: Heat transfer and interactions
- **Authors:** Krüger, M.; Emig, T.; Kardar, M.
- **Source:** Phys. Rev. Lett. 106, 210404 (2011). DOI 10.1103/PhysRevLett.106.210404. arXiv numbering: (1) p. 1; (3)-(6) p. 2. Copy read: arXiv:1102.3891v2, 2026-12-03; journal text not read, numbering not compared
- **Kind:** paper
- **Used for:** the field correlator of bodies at different temperatures in an environment, and force and heat flux as surface integrals around one body
- **Mathlib:** none found, searched 2026-12-03
- **Ledger:** none yet

### [MullerKruger2016] Anisotropic particles near surfaces: Self-propulsion and friction
- **Authors:** Müller, B.; Krüger, M.
- **Source:** Phys. Rev. A 93, 032511 (2016). DOI 10.1103/PhysRevA.93.032511. arXiv numbering: (2)-(6) p. 2; (7)-(10) p. 3; (15), (16) p. 4; (19)-(22) p. 5; Figs. 6, 7 p. 7. Copy read: arXiv:1510.08376v2, 2026-12-03; journal text not read, numbering not compared
- **Kind:** paper
- **Used for:** the net non-equilibrium force on an isolated body of arbitrary shape and its small-size asymptotics; the lateral force near a plate
- **Mathlib:** none found, searched 2026-12-03
- **Ledger:** none yet

### [Reid2017] Photon Torpedoes and Rytov Pinwheels: Integral-Equation Modeling of Non-Equilibrium Fluctuation-Induced Forces and Torques on Nanoparticles
- **Authors:** Reid, M. T. H.; Miller, O. D.; Polimeridis, A. G.; Rodriguez, A. W.; Tomlinson, E. M.; Johnson, S. G.
- **Source:** arXiv:1708.01985v1 (2017); no journal reference on the arXiv page, journal version not checked. (1d) p. 6; (9)-(11) p. 9; (14) p. 10; (16) p. 11; Fig. 3 p. 12; (17) p. 13; pp. 14, 16. Copy read: arXiv:1708.01985v1, 2026-12-03
- **Kind:** paper
- **Used for:** integral-equation trace formulas for non-equilibrium fluctuation-induced force and torque on bodies of arbitrary shape, and numerical values for warm particles in a cold environment
- **Mathlib:** none found, searched 2026-12-03
- **Ledger:** none yet

### [KawkaVanTiggelen2010] Quantum Electrodynamics of Casimir Momentum: Momentum of the Quantum Vacuum?
- **Authors:** Kawka, S.; van Tiggelen, B. A.
- **Source:** Europhys. Lett. 89, 11002 (2010). DOI 10.1209/0295-5075/89/11002. arXiv numbering: (1) p. 1; (2)-(6) p. 2; (7), (8) p. 3; (9)-(11) p. 4. Copy read: arXiv:0908.4390v2, 2026-12-03; journal text not read, numbering not compared
- **Kind:** paper
- **Used for:** the conserved pseudo-momentum of a harmonic oscillator in crossed static fields and its one-loop vacuum contribution after mass renormalization
- **Mathlib:** none found, searched 2026-12-03
- **Ledger:** none yet

### [RikkenVanTiggelen2011] Magneto-electric momentum transfer to atoms and molecules
- **Authors:** Rikken, G. L. J. A.; van Tiggelen, B. A.
- **Source:** arXiv:1107.5284v1 (2011); no journal reference on the arXiv page, journal version not checked. (1)-(3) PDF p. 1; (4), (5) PDF p. 2; Table I PDF p. 4. Copy read: arXiv:1107.5284v1, 2026-12-03
- **Kind:** paper
- **Used for:** measured momentum transfer to gases in crossed oscillating electric and static magnetic fields, compared with the Abraham force and with a vacuum-fluctuation contribution
- **Mathlib:** none found, searched 2026-12-03
- **Ledger:** none yet
