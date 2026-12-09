# Reserve Rigidity of Magic-State $\Lambda$-Polytopes under Adaptive Clifford-Gadget Computation

Daniel Fredriksen, Quantyra Inc. (ORCID [0009-0002-9123-7435](https://orcid.org/0009-0002-9123-7435)) · [Manuscript](manuscript.pdf) · [LaTeX source](manuscript.tex) · DOI: [10.5281/zenodo.24992204](https://doi.org/10.5281/zenodo.24992204)

This preprint establishes exact facial rigidity theorems for the Zurel–Okay–Raussendorf $\Lambda$-polytopes $\Lambda_N$ along magic-state tensor powers $\rho_+^{\otimes m}$ and along intermediate product states $|\varphi\rangle\langle\varphi| \otimes \rho_+^{\otimes m}$ produced by unitary Clifford+$T$ prefixes (e.g., via $S^b$-corrected $T$-gadgets):

1. **Exact Double Description and static all-$m \ge 3$ rigidity (Theorem 1):** Exact $\mathbb{Q}(\sqrt2)$ Double Description (independently certified by exact $1$-skeleton edge-shooting closure) enumerates $\Lambda_2^{\mathrm{diag}}$ ($13$ distinct stabilizer $A$-moment functionals reducing to $6$ non-redundant facets, $8$ vertices, $1$ $B_2$-orbit, $2$-dim quadrilateral face at $\rho_+^{\otimes 2}$) and $\Lambda_3^{\mathrm{diag}}$ ($89$ distinct functionals reducing to $28$ non-redundant facets, $176$ vertices, $8$ $B_3$-orbits, exact odd-prime denominators $\{3,7,11\}$ in $104$ vertices). In full $\Lambda_3$, the minimal face through $\rho_+^{\otimes 3}$ has dimension $39$ (binding rank $24/63$), while for every $m \ge 3$ the $A$-dephased minimal face through $\rho_+^{\otimes m}$ collapses to the $1$-dimensional segment through $\rho_+^{\otimes m}$ and $\rho_-^{\otimes m}$ with endpoint parameter $\gamma_m \le 1 + 2/((\sqrt2+1)^{2m}-1)$ (attained at $\gamma_3 = 5\sqrt2/7$ and $\gamma_4 = 17\sqrt2/24$).
2. **Dynamic reserve rigidity (Theorem 2):** For any $n$-qubit state $\varphi = U|0^n\rangle$ of $T$-count $k$ and reserve $m \ge \max(3, k+1)$, every operator $Y \in \Lambda_{n+m}$ supported in a convex decomposition of $|\varphi\rangle\langle\varphi| \otimes \rho_+^{\otimes m}$ dephases on the reserve to $Y_+ \otimes \rho_+^{\otimes m} + Y_- \otimes \rho_-^{\otimes m}$ where $Y_+$ and $Y_-$ vanish identically on $\varphi^\perp$ and $(\varphi^\sigma)^\perp$, respectively, cutting out a reserve-$A$-dephased face of exact affine dimension $2^{n+2} - 3$ (linear solution dimension $2^{n+2} - 2$).
3. **Exponential cross-term suppression and sharpness (Theorems 3 & 4):** Whenever $m \ge \max(3, k + 2j)$, cross-term matrix elements obey $|\operatorname{Re}e_x|, |\operatorname{Im}e_x|, |\operatorname{Re}e'_x|, |\operatorname{Im}e'_x| \le 1/(2((1+\sqrt2)^j - (1+\sqrt2)^{-j}))$ and cross-term vectors obey $\|\eta\|, \|\eta'\| \le 2^{n/2}/(\sqrt2((1+\sqrt2)^j - (1+\sqrt2)^{-j}))$ (though nonzero cross terms occur: at $n=1, m=3, \varphi=|0\rangle$, the feasible slice $\alpha=1, \beta=0, \eta'=0$ is the exact square $|\operatorname{Re} e|, |\operatorname{Im} e| \le (5\sqrt2 - 7)/2$), forcing every supported component to return the bias $\alpha p + \beta \sigma(p)$ of any single-use, $b$-independent adaptive $T$-gadget continuation up to error $\delta$ once $2j = O(n + \log(1/\delta))$. Exact enumeration over all $1{,}080$ ($m=2$) and $36{,}720$ ($m=3$) stabilizer states witnesses sharpness of both $m \ge 3$ and $m \ge k+1$ at $(m,k)=(2,0)$ and $(3,3)$ ($n=1$).

## Reproduce the verification

Run with Python 3.10 or later from this directory (standard library only; runtime ~1–2 minutes due to exact enumeration of all $36{,}720$ four-qubit stabilizer states):

~~~sh
python -B -W error verify.py
~~~

To rebuild the PDF reproducibly with Tectonic 0.17.0:

~~~sh
SOURCE_DATE_EPOCH=1796688000 tectonic manuscript.tex
~~~

(On Windows PowerShell: `$env:SOURCE_DATE_EPOCH="1796688000"; tectonic manuscript.tex`.)

## Scope & disclaimers

No external unproven hypotheses are assumed; finite polyhedral and sharpness counts are computer-assisted in exact $\mathbb{Q}(\sqrt2)$ arithmetic (with independent $1$-skeleton completeness certificates for $\Lambda_2^{\mathrm{diag}}$ and $\Lambda_3^{\mathrm{diag}}$, and double-precision checks for explicit 4-qubit and 8-qubit test-state projections and 400 random cross-term identities), while all-$m$, all-$n$, and all-$j$ results rest on the analytic proofs in `manuscript.tex`. Nothing here resolves ordinary $\mathrm{BPP}$ versus $\mathrm{BQP}$ or bounds general classical simulation algorithms that do not maintain a $\Lambda$-polytope state. This is an informal AI-assisted mathematical preprint with executable checks, not Lean formalization or human peer review. Licensed under CC BY 4.0 ([LICENSE](LICENSE)).
