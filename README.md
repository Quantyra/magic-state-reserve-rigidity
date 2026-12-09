# Reserve Rigidity of Magic-State $\Lambda$-Polytopes under Adaptive Clifford-Gadget Computation

Daniel Fredriksen, Quantyra Inc. (ORCID [0009-0002-9123-7435](https://orcid.org/0009-0002-9123-7435)) · [Manuscript](manuscript.pdf) · [LaTeX source](manuscript.tex) · DOI: [10.5281/zenodo.24992204](https://doi.org/10.5281/zenodo.24992204)

This preprint establishes exact facial rigidity theorems for the Zurel–Okay–Raussendorf $\Lambda$-polytopes $\Lambda_N$ along magic-state tensor powers $\rho_+^{\otimes m}$ and along intermediate states $|\varphi\rangle\langle\varphi| \otimes \rho_+^{\otimes m}$ of adaptive Clifford+$T$ gadget computations:

1. **Exact Double Description and static all-$m \ge 3$ rigidity (Theorem 1):** Exact $\mathbb{Q}(\sqrt2)$ Double Description enumerates $\Lambda_2^{\mathrm{diag}}$ ($8$ vertices, $1$ $B_2$-orbit, $2$-dim face at $\rho_+^{\otimes 2}$) and $\Lambda_3^{\mathrm{diag}}$ ($89$ facets, $176$ vertices, $8$ $B_3$-orbits, odd-prime denominators $\{3,7,11\}$ in $104$ vertices). In full $\Lambda_3$, the minimal face through $\rho_+^{\otimes 3}$ has dimension $39$ (binding rank $24/63$), while for every $m \ge 3$ its $A$-dephased image collapses to the $1$-dimensional segment joining $\rho_+^{\otimes m}$ and $\rho_-^{\otimes m}$ with endpoint parameter $\gamma_m \le 1 + 2/((\sqrt2+1)^{2m}-1)$ (attained at $\gamma_3 = 5\sqrt2/7$ and $\gamma_4 = 17\sqrt2/24$).
2. **Dynamic reserve rigidity (Theorem 2):** For any $n$-qubit state $\varphi = U|0^n\rangle$ of $T$-count $k$ and reserve $m \ge \max(3, k+1)$, every operator $Y \in \Lambda_{n+m}$ supported in a convex decomposition of $|\varphi\rangle\langle\varphi| \otimes \rho_+^{\otimes m}$ dephases on the reserve to $Y_+ \otimes \rho_+^{\otimes m} + Y_- \otimes \rho_-^{\otimes m}$ where $Y_+$ and $Y_-$ vanish identically on $\varphi^\perp$ and $(\varphi^\sigma)^\perp$, respectively, cutting out a dephased face of exact affine dimension $2^{n+2} - 3$ (linear solution dimension $2^{n+2} - 2$).
3. **Exponential cross-term suppression and sharpness (Theorems 3 & 4):** Whenever $m \ge k + 2j$, cross terms obey $\|\eta\|, \|\eta'\| \le 2^{n/2}/(\sqrt2((1+\sqrt2)^j - (1+\sqrt2)^{-j}))$ (though nonzero cross terms occur: at $n=1, m=3, \varphi=|0\rangle$, the feasible slice is the exact square $|\operatorname{Re} e|, |\operatorname{Im} e| \le (5\sqrt2 - 7)/2$), forcing every supported component to return the gadget-continuation bias $\alpha p + \beta \sigma(p)$ up to exponentially small error. Exact enumeration over all $1{,}080$ ($m=2$) and $36{,}720$ ($m=3$) stabilizer states confirms neither $m \ge 3$ nor $m \ge k+1$ can be dropped.

## Reproduce the verification

Run with Python 3.10 or later from this directory (standard library only):

~~~sh
python -B -W error verify.py
~~~

To rebuild the PDF reproducibly with Tectonic 0.17.0:

~~~sh
SOURCE_DATE_EPOCH=1796774400 tectonic manuscript.tex
~~~

## Scope, limitations, and license

Ordinary BPP versus BQP remains open. All theorems are self-contained with zero external premises. This is an informal AI-assisted mathematical preprint with executable exact checks, not Lean formalization or human peer review. Licensed under [CC BY 4.0](LICENSE).
