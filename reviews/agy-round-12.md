> Provider-native AI review. Local workspace paths are redacted; scientific text and verdict are preserved verbatim. Original-byte SHA-256 and runtime metadata are recorded in `review-evidence.json`. Reviewer notes require disposition and are not additional manuscript claims.

# Independent Prepublication Review (`agy` Lens — Round 12: Resources & Reproducibility)

**Preprint:** *Reserve Rigidity of Magic-State $\Lambda$-Polytopes under Adaptive Clifford-Gadget Computation*  
**Frozen candidate commit:** `ad0de8a67e820884a01f16a4943a17623a36e3da`  
**Frozen workspace:** `[private review workspace]/frozen/magic-state-reserve-rigidity`  
**Reviewed files:** [manuscript.tex]([local source reference]), [verify.py]([local source reference]), [README.md]([local source reference]), [CITATION.cff]([local source reference]), [.zenodo.json]([local source reference]), [LICENSE]([local source reference]), [.gitattributes]([local source reference]), [.gitignore]([local source reference])

---

## 1. Explicit Verdict

**Verdict: `GO-WITH-NOTES`**

All executable checks in [verify.py]([local source reference]) pass under `python -B -W error verify.py` (`EXIT_CODE=0`, runtime `136.04 s` on Python 3.14.10) with no warnings and full consistency across exact $\mathbb{Q}$, $\mathbb{Q}(\sqrt{2})$, and $\mathbb{Q}(\zeta_8)$ arithmetic, Double Description, 1-skeleton edge-shooting certification, and metadata wrappers. There are **no** `BLOCKER` or `MAJOR` findings; one `MINOR` expository nuance in the Theorem 1(1) 1-skeleton justification and four verification `NOTE`s are recorded below. Ordinary $\mathrm{BPP}$ versus $\mathrm{BQP}$ remains open, and this preprint is informal AI-assisted mathematics with executable checks (not Lean formalization or human peer review).

---

## 2. Numbered Findings

1. **`MINOR` — Parenthetical boundedness justification in the 1-skeleton completeness proof**  
   - **Location:** [manuscript.tex]([local source reference]) (Proof of Theorem 1(1)); [verify.py]([local source reference]) (`certify_1skeleton_completeness`).  
   - **Explanation:** The proof text states: *"shooting every ray to a finite blocking facet---certifying boundedness---and confirming every landing point belongs to the candidate vertex set; by connectedness of the $1$-skeleton of a bounded convex polytope, this certifies both vertex completeness and facet sufficiency independently of Double Description."*  
     At a *single* vertex $v$, blocking every extreme ray of the tangent cone $T_v(P_F)$ does not by itself rule out an unbounded recession direction in the interior of $T_v(P_F)$ (a conic combination of two blocked extreme rays can satisfy all non-tight facets). However, the actual certificate in `certify_1skeleton_completeness` checks *every* $B_m$-orbit of `verts` (and verifies $B_m$-invariance of both `moms` and `verts`), which *does* prove boundedness and completeness unconditionally via supporting-hyperplane duality: for any $\ell \in \mathbb{R}^d$, minimizing $\ell \cdot x$ over the finite set `verts` gives a minimizer $v^* \in \mathrm{verts}$; since every extreme ray of the pointed cone $T_{v^*}(P_F)$ hits another point of `verts`, $\ell \cdot d \ge 0$ on all extreme rays and hence on all $x - v^* \in T_{v^*}(P_F) \supseteq P_F - v^*$, establishing $P_F = \operatorname{conv}(\mathrm{verts})$ without assuming boundedness a priori.  
   - **Recommended fix:** In [manuscript.tex]([local source reference]), replace *"certifying boundedness"* / *"connectedness of the $1$-skeleton of a bounded convex polytope"* with a brief mention that checking all orbits forces every linear functional $\ell$ minimized on `verts` to be minimized on all of $P_F$ (hence $P_F = \operatorname{conv}(\mathrm{verts})$ directly, simultaneously certifying boundedness, vertex completeness, and facet sufficiency).

2. **`NOTE` — Exact arithmetic vs. floating-point boundary and code soundness**  
   - **Location:** [verify.py]([local source reference]), [verify.py]([local source reference]), [verify.py]([local source reference]); [manuscript.tex]([local source reference]); [README.md]([local source reference]).  
   - **Explanation:** Audit confirms a strict separation between exact and floating-point arithmetic:
     - All polyhedral, rank, denominator, and Kraus-cancellation checks (`double_description_exact`, `certify_1skeleton_completeness`, `rank_q_sqrt2`, `rank_rational`, `dephased_rows`, `check_theorem_1`, exact Table 1 kernel ranks and `basis6` spanning check, exact cross-term feasibility square `|(Re e, Im e)|_inf <= (5*sqrt2-7)/2`, and $T$-gadget Kraus dephasing cancellation over $\mathbb{Q}(\zeta_8)$) use exact `int` / `Fraction` arithmetic over $\mathbb{Q}$, $\mathbb{Q}(\sqrt{2})$, and $\mathbb{Q}(\zeta_8)$.
     - Floating-point arithmetic (`float`/`complex`, `< 1e-12` tolerance, observed worst discrepancy `2.50e-16`) is strictly confined to lines 819–1025 (`4a` explicit 4-qubit state-vector projections, `4a'` explicit 8-qubit state-vector projections, and `4b` 400 seeded random cross-term quadratic-form trials at $j=1,2$) and never feeds into any exact assertion.
     - All assertions in [verify.py]([local source reference]) are genuine and non-trivial: `lagrangian_bases(n)` checks exact isotropic subspaces (`15, 135, 2295` bases yielding `60, 1080, 36720` stabilizer states); `phase_exp` correctly computes $i$-phase exponents for $P(x_a, z_a)P(x_b, z_b)$ with `assert ph2 in (0, 2)`; Double Description runs in both presorted and reversed non-presorted input order at both $m=2$ and $m=3$; and `check_theorems_2_and_3` upgrades `dim == 6` at $n=1, m=3, k \in \{0,1,2\}$ by verifying exact orthogonality of all binding stabilizer rows against the 6 linearly independent basis operators `basis6` of Eqs. (4)–(5).
   - **Recommended fix:** None required.

3. **`NOTE` — Odd-prime denominators and bit-complexity / scaling bounds**  
   - **Location:** [manuscript.tex]([local source reference]) (Theorem 1(1)), [manuscript.tex]([local source reference]) (Theorem 3); [verify.py]([local source reference]).  
   - **Explanation:**
     - In [verify.py]([local source reference]), denominators are extracted from the $\mathbb{Q}$-coordinates `(x[0], x[1])` in $\mathbb{Q}(\sqrt{2})$ across all $B_3$-orbit representatives of $\Lambda_3^{\mathrm{diag}}$ (which suffices for all $176$ vertices because $B_3$ only permutes and negates coordinates). The check `{d for d in denoms if (d & (d - 1)) != 0} == {3, 7, 11}` verifies that no non-power-of-two denominator other than the exact primes $\{3, 7, 11\}$ appears anywhere among the $104$ vertices in the $4$ odd-denominator orbits.
     - In Theorem 3(1) and 3(3), the cross-term bound $1/(2((1+\sqrt{2})^j - (1+\sqrt{2})^{-j}))$ and vector bound $\|\eta\|, \|\eta'\| \le \sqrt{2^n - 1}/(\sqrt{2}(R - R^{-1})) < 2^{n/2}/(\sqrt{2}(R - R^{-1}))$ hold analytically for all $n, k, j \ge 1$. Because $O_-$ is the compression $\bra{T^\perp}^{\otimes m} O \ket{T^\perp}^{\otimes m}$, $\|O_-\| \le \|O\| \le 1$, ensuring $|\sigma(p)| \le 1$ so $\sqrt{1 - \sigma(p)^2}$ is always real and well-defined; hence padding $2j = O(n + \log(1/\delta))$ forces $|\epsilon| \le \delta$ without dependence on $\alpha, \beta$.
     - Asymptotic resource boundary of `verify.py` itself: exact Lagrangian enumeration scales super-exponentially ($2^n \prod_{k=0}^{n-1}(2^{n-k}+1)$: $36{,}720$ at $N=4$, whereas $N=5$ would be $2{,}423{,}520$) and the outer box in `double_description_exact` has $2^{2^t - 1}$ initial vertices ($128$ at $t=3$ vs. $32{,}768$ at $t=4$). The preprint accurately restricts computer-assisted enumeration to $N \le 4$ (and DD to $t \le 3$) and rests general all-$m$, all-$n$, and all-$j$ results on its analytic proofs.
   - **Recommended fix:** None required.

4. **`NOTE` — Metadata, wrapper consistency, and observed runtime**  
   - **Location:** [README.md]([local source reference]), [CITATION.cff]([local source reference]), [.zenodo.json]([local source reference]), [manuscript.tex]([local source reference]), [manuscript.tex]([local source reference]).  
   - **Explanation:** Title, author (`Daniel Fredriksen`, `Quantyra Inc.`, ORCID `0009-0002-9123-7435`), version (`1.0.0`), license (`CC-BY-4.0`), DOI (`10.5281/zenodo.24992204`), release/publication date (`2026-12-08`, matching `SOURCE_DATE_EPOCH=1796688000` = `2026-12-08T00:00:00Z`), numerical counts, and all 13 arXiv reference DOIs match across all files (`ozr22` is a journal erratum without an arXiv identifier in `\bibitem{ozr22}`, hence absent from `.zenodo.json`'s arXiv `related_identifiers`). [README.md]([local source reference]) states *"runtime ~1–2 minutes"* and requires Python 3.10+ (`int.bit_count()`); observed wall-clock runtime on this host was `136.04 s` (~2.27 min), consistent with the stated range. Both [manuscript.pdf]([local source reference]) and [LICENSE]([local source reference]) linked in `README.md` are present in the directory.
   - **Recommended fix:** None required (optionally widen *"~1–2 minutes"* to *"~1–3 minutes"* in `README.md` if desired).

---

## 3. Actual Verification Scope, Operations Performed, and Limitations

### Operations & Tools Performed
- **File inspection & integrity verification:** Read every tracked text file in full ([manuscript.tex]([local source reference]), [verify.py]([local source reference]), [README.md]([local source reference]), [CITATION.cff]([local source reference]), [.zenodo.json]([local source reference]), [LICENSE]([local source reference]), [.gitattributes]([local source reference]), [.gitignore]([local source reference])) and verified SHA-256 digests of all files against the frozen manifest. No files were modified and no git write commands were executed.
- **Live Python verification:** Executed inside `[private review workspace]\frozen\magic-state-reserve-rigidity` on `Python 3.14.10`:
  - **Command:** `python -B -W error verify.py` (wrapped in PowerShell `[System.Diagnostics.Stopwatch]` timing)
  - **Exit code:** `0`
  - **Runtime:** `136.0356347` seconds (2m 16s)
  - **Complete verbatim stdout:**
```text
[PASS] Theorem 1: exact DD Lambda_2^diag (13 functionals -> 6 facets, 8 verts, 1 orbit, dim F_2=2) & Lambda_3^diag (89 functionals -> 28 facets, 176 verts, 8 orbits, exact odd primes {3,7,11} in 104/176 verts); full Lambda_3 face dim = 39 (rank 24/63); t=3,4 exact gamma_3=5*sqrt2/7, gamma_4=17*sqrt2/24
[PASS] Theorems 2, 3 & 4: n=1, m=3 exact solution dims by T-count = {0: 6, 1: 6, 2: 6, 3: 7, 5: 8} (ranks {0: 26, 1: 26, 2: 26, 3: 25, 5: 24}; rigid=6 for k<=2, breaks to 7 at k=3, 8 at k=5); m=2 fails already at k=0,1 ({0: 7, 1: 8}, ranks {0: 9, 1: 8}); exact cross-term feasible square |(Re e, Im e)|_inf <= (5*sqrt2-7)/2 = 0.035534; explicit 4q & 8q Clifford test-state projections & 400 random cross-term identities match to 2.50e-16
ALL VERIFICATION CHECKS PASSED.
```
- **Mathematical & code audit:** Independently checked all proofs and identities in Theorems 1–4 ($\sigma$ Galois properties, outer box bounds, Fukuda–Prodon DD adjacency test and 1-skeleton ray-shooting logic, singlet binding & $M^{\otimes(m-2)}$ invertibility, Markov concentration & edge cases $c_v > 1$ and $\delta < \gamma_m - 1$, gadget pullback $G_U$ & Kraus cancellation $D_b(T), D_b(T^\perp)$, stabilizer-projector span of $\mathrm{Herm}(\ket{0^n}^\perp)$, $\ket{\tau_{\mathrm{dir}}(q)}/\ket{\tau_{\mathrm{mir}}(q)}$ test states, Cauchy–Schwarz readout bound, and Table 1 ranks).

### Operations Explicitly Not Performed & Limitations
- **PDF rebuild not run:** Did not run `tectonic manuscript.tex` to rebuild or diff `manuscript.pdf` (read-only audit of the frozen copy).
- **Primary-literature web search not run:** Assigned to the `agy` (Resources and Reproducibility) lens; external literature verification is outside this lens's scope (assigned to the `grok` lens).
- **Python 3.10 runtime not directly tested:** Executed on `Python 3.14.10`; Python 3.10 compatibility (`int.bit_count()`, standard library imports) was checked by inspection only.
- **No formal proof assistant:** As stated in the preprint, this review audits informal AI-assisted mathematics and executable Python checks, not a Lean formalization or formal human peer review.
