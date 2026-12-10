> Provider-native AI review. Local workspace paths are redacted; scientific text and verdict are preserved verbatim. Original-byte SHA-256 and runtime metadata are recorded in `review-evidence.json`. Reviewer notes require disposition and are not additional manuscript claims.

I'll start with targeted searches on the cited Λ-polytope papers and on closer unreferenced work about faces through magic-state tensor powers.**Verdict: `GO-WITH-NOTES`**

The four theorems are scoped to the Λ-polytope model, and the BPP-versus-BQP and AI-assisted disclaimers match across `manuscript.tex`, `README.md`, `CITATION.cff`, and `.zenodo.json`. Citation metadata for the eleven primary papers checks out. I found no counterexample to the quantifiers I re-derived. The notes below are attribution and scope wording, not failures of Theorems 1–4.

## Findings

1. **MINOR.** `manuscript.tex` line 37 (abstract). The sentence “every \(N\)-qubit quantum state admits a convex decomposition into elements of” \(\Lambda_N\) is true because every state already lies in \(\Lambda_N\) as defined in (1): trace 1 and nonnegative on stabilizer projectors. Zurel–Okay–Raussendorf, Phys. Rev. Lett. 125, 260404 (2020), arXiv:2004.01992, prove a decomposition into vertices of \(\Lambda_N\) (a finite hidden-variable model whose sample space does not grow with circuit length). **Fix:** say “convex combination of vertices of \(\Lambda_N\)”.

2. **MINOR.** `manuscript.tex` line 45. “Tracking phase-space labels under pairwise-commuting Pauli measurements requires \(2N^2+3N\) classical bits” cites arXiv:2305.17287. That paper’s Theorem 2 is an upper bound: any computation consisting of \(n\) independent pairwise-commuting Pauli measurements on a fixed magic state \(|M\rangle^{\otimes n}\) can be simulated by their Algorithm 2 using \(2n^2+3n\) bits. The hypothesis match (pairwise-commuting Paulis, not general adaptive circuits) is right; the verb “requires” reads as a lower bound. **Fix:** “is carried by a label of \(2N^2+3N\) bits in their simulation”.

3. **MINOR.** `manuscript.tex` line 45, clause on Okay–Yücel–Ipek, arXiv:2410.23734. Their Theorem 3 identifies the local polytope \(\Lambda_n^\ell\) with the no-signaling polytope \(\mathrm{NS}_n\) of the \((n,3,2)\) Bell scenario, via a subset of the half-space inequalities that define \(\Lambda_n\). So \(\Lambda_n\subseteq\Lambda_n^\ell\). At \(n=1\) every stabilizer state is local, so the two polytopes agree; strict containment starts at \(n\ge 2\), where entangled stabilizer inequalities are dropped. “Strictly containing \(\Lambda_n\)” and “multipartite Bell non-signaling polytopes” omit both the \((n,3,2)\) scenario and the \(n=1\) equality. **Fix:** “\(\Lambda_n^\ell=\mathrm{NS}_n\) for the \((n,3,2)\) scenario, containing \(\Lambda_n\), strictly for \(n\ge 2\)”.

4. **MINOR.** `README.md` line 9. “Exact enumeration over all 1,080 (\(m=2\)) and 36,720 (\(m=3\)) stabilizer states confirms neither \(m\ge 3\) nor \(m\ge k+1\) can be dropped.” Theorem 4 (`manuscript.tex` lines 234–236) and `.zenodo.json` restrict that sharpness statement to one data qubit. Those counts are exactly the \(n=1\) totals (\(1+m\in\{3,4\}\) qubits). The README sentence drops “at \(n=1\)”. **Fix:** copy the zenodo qualifier “at \(n=1\)”.

5. **NOTE.** `manuscript.tex` line 45 attributes “efficient update rules for CNC vertices” to arXiv:2104.05822. That paper’s published Theorem 2 is the lifting \(U(X\otimes\Pi_\sigma)U^\dagger\), and Theorem 3 is the simulation reduction for lifted vertices. The erratum (Quantum Inf. Comput. 22, 627–628, 2022) says the lifting statement stands and repairs a gap in the proof; the manuscript’s “proof repair” wording matches the erratum PDF header. The earlier phase-space sampler is a different paper: Raussendorf, Bermejo-Vega, Tyhurst, Okay, and Zurel, Phys. Rev. A 101, 012350 (2020), arXiv:1905.05374, with an erratum in Phys. Rev. A 105 (2022). It is not cited. The \(T\)-gadget used from Theorem 1(3) onward is the Bravyi–Kitaev injection (Phys. Rev. A 71, 022316, 2005), also uncited. Neither omission contradicts a stated theorem. **Fix:** add both as background citations.

6. **NOTE.** `manuscript.tex` lines 248–249. The priority paragraph correctly separates this polar-face work from Heinrich–Gross (primal stabilizer polytope, \(\ell_1\) robustness of magic, symmetry reduction to dimension \(n\); Quantum 3, 132, 2019, arXiv:1807.10296), from vertex lifting, and from the aborted full-\(\Lambda_3\) Double Description. I did not find Theorems 1–4 in the abstracts or the targeted extracts below. The manuscript already says a literature search does not certify priority. That sentence should stay. Absence of hits is not a novelty proof.

## What the citations actually support

Checked against arXiv abs pages, publisher headers, and short targeted extracts. No full paper was ingested.

| Key | Manuscript | What the source supports |
|---|---|---|
| zor20 | PRL 125, 260404 (2020); 2004.01992 | Hidden-variable model: probabilistic update on a finite phase space; size set by the number of magic states. |
| ozr21 | QIC 21, 1091–1110 (2021); 2104.05822 | Lifting theorem. Published PDF: 60 inequalities and 22,320 vertices of \(\Lambda_2\) in 8 Clifford orbits. arXiv journal-ref field wrongly prints the ISSN 1533-7146 as a page range; the manuscript’s pages are the published ones. |
| ozr22 | QIC 22, 627–628 (2022) | Matches Rinton Vol. 22, No. 7&8 (2022) 0627–0628. An INSPIRE record saying Vol. 23 (2023) is the database error. |
| io23 | 2312.10734 | Degenerate vertices of \(\Lambda_2\) include coordinates \(\pm 1/3,\pm 2/3\). Conclusion: \(\Lambda_3\subset\mathbb{R}^{63}\), 1080 stabilizer inequalities, Double Description hits an intermediate-vertex explosion. “Denominator-3” and the abort sentence are fair. |
| rozf23 | Quantum 7, 979 (2023); 2110.11631 | No Clifford-covariant Wigner function in any even local dimension; obstructions are cohomological. |
| zor24 | PRX Quantum 5, 030343 (2024); 2305.17287 | \(2n^2+3n\) bits suffice for the pairwise-commuting case (see finding 2). |
| zorh24 | Quantum 8, 1323 (2024); 2110.12318 | Λ model extended to qudits of any dimension. |
| zcr25 | PRA 112, 042602 (2025); 2307.16034 | A Jordan–Wigner quasiprobability polytope contained in \(\Lambda\), with some shared vertices. “Subpolytopes” is the manuscript’s paraphrase, and it matches that containment. |
| oyi24 | 2410.23734 (v2, 16 Oct 2026) | \(\Lambda_n^\ell\) identified with \((n,3,2)\) no-signaling. No journal listed; manuscript cites arXiv only. See finding 3. |
| okay26 | Res. Math. Sci. 13:55 (2026); 2510.07540; 10.1007/s40687-026-00626-x | Polyhedral classical simulators unifying Gottesman–Knill, magic states, and measurement-based computation. “Instrument calculus” is a gloss. |
| zd26 | 2602.22336 (v2 exists, 30 Sep 2026) | Spectral polytope for absolutely stabilizer states. No journal; manuscript cites arXiv only and does not pin v1 vs v2. |
| hg19 | Quantum 3, 132 (2019); 1807.10296 | Robustness of magic; symmetries of the primal stabilizer polytope reduce the \(|T\rangle^{\otimes n}\) program to dimension \(n\). |

`.zenodo.json` lists the same eleven arXiv DOIs. `CITATION.cff` marks the work `unpublished`, names the Zenodo DOI, and states that BPP versus BQP is open and that the preprint is not Lean-certified or peer-reviewed. The same two sentences appear in the abstract, the README scope section, and the Zenodo description.

## Adversarial checks that did not break

These are hand checks of the stated identities. I did not re-run `verify.py`.

- Galois element. \(\mathrm{Gal}(\mathbb{Q}(\zeta_8)/\mathbb{Q}(i))\) is order 2 and sends \(\sqrt{2}\mapsto-\sqrt{2}\), hence \(\zeta_8\mapsto-\zeta_8\). It fixes \(i\), commutes with conjugation because \(\sigma(\zeta_8^{-1})=-\zeta_8^{-1}\), fixes stabilizer projectors (entries in \(\mathbb{Q}(i)\)), sends \(T\mapsto ZT\) and \(T^\dagger\mapsto ZT^\dagger\), and sends \(H\mapsto -H\) with the sign cancelling in conjugation. The manuscript’s list matches.
- \(T=ST^\dagger\) holds with no extra phase. Both are diagonal, so “insert \(Z\) beside \(T^\dagger\)” is unambiguous. \(\langle T|\mathrm{CNOT}(|\psi\rangle|0\rangle)=T^\dagger|\psi\rangle/\sqrt{2}\) and \(\langle T^\perp|\cdots=ZT^\dagger|\psi\rangle/\sqrt{2}\) both expand correctly in the computational basis.
- Singlet elimination. \(\det M=1/\sqrt{2}\). For a mixed sign with pattern \((+,+,-)\), three opposite-bit transpositions give \(q= -q\). The step needs \(m\ge 3\); \(m=2\) is excluded and Table 1 shows the \(m=2\) face is not rigid.
- Product bounds. \(\gamma_3^{\mathrm{prod}}=5\sqrt{2}/7\) and \(\gamma_4^{\mathrm{prod}}=17\sqrt{2}/24\), and the closed form \(1+2/((\sqrt{2}+1)^{2m}-1)\) matches \((a^m+b^m)/(a^m-b^m)\) for \(a=1+1/\sqrt{2}\). The manuscript claims equality with \(\gamma_m\) only for \(m=3,4\), by enumeration, and only the inequality for general \(m\).
- Markov. \(|\mathrm{Tr}(O_C X_v)-f_C|=|c_v-1|\,|f_C-\sigma(f_C)|/2\le|1-c_v|\). For \(\delta\ge\gamma_m-1\), the event \(c_v>1\) cannot fail the \(\delta\)-ball. For \(\delta<\gamma_m-1\) the printed bound is allowed to go nonpositive. Mean of \(c_v\) is 1, so the Markov variable \(\gamma_m-c_v\) is the right one. Zero variance for rational \(f_C\) is stated as a structural fact inside a Λ decomposition, not as an algorithm.
- Cross-term constant. \(g_+/g_-=-i(1+\sqrt{2})\). The sign I first got for \(h_+/h_-\) was wrong: \(Z|-\rangle=|+\rangle\), so \(h_+/h_-=1/z\). Then \((R+R^{-1})/(2(R^2-R^{-2}))=1/(2(R-R^{-1}))\), and \(\|\eta\|\le\sqrt{2^n-1}/(\sqrt{2}(R-R^{-1}))\). Also \((1+\sqrt{2})^{-3}/2=(5\sqrt{2}-7)/2\). Theorem 3(2) explicitly says this square shows nonzero cross terms, not sharpness of the constant \(1/4\).
- Dimension count. Real parameters \((\alpha,\beta,\eta,\eta')\) give \(2+4(2^n-1)=2^{n+2}-2\), then trace 1 cuts the affine dimension to \(2^{n+2}-3\). The maximally mixed state makes \(\Lambda_N\) full-dimensional in the trace-1 space, so a binding rank of 24 among the 36 tight stabilizers at \(\rho_+^{\otimes 3}\) yields face dimension \(63-24=39\). Dephasing that face lands in the segment \(F_3\); the manuscript does not claim the 39-dimensional face itself becomes 1-dimensional.
- Padding arithmetic in the operational paragraph. With \(K\) magic states already budgeted, \(P=K+O(n+\log(1/\delta))\) extra states keep \(m\ge k+O(n+\log(1/\delta))\) through \(k=K\). An unpadded register fails \(m\ge k+1\) once \(k>K/2\). At the rigidity threshold \(m=k+1\) the cross-term theorem does not apply (\(j\ge 1\) needs two further reserve qubits). The operational paragraph asks for that extra padding rather than claiming exponentially small error at \(m=k+1\).
- Table 1 parenthetical. Dimension above 6 at \(m=3\) rules out a synthesis with \(T\)-count at most 2. It does not claim the displayed \(T\)-count 5 circuit is optimal. That reading is correct.
- `verify.py` line 250 documents that the dephased rank routines only support \(n_{\mathrm{data}}\in\{0,1\}\). The all-\(n\) statements are analytic, as the README says. I did not execute the script.

## Verification scope

**Searches actually run:** 2004.01992; 2104.05822 and the QIC erratum; 2312.10734 denominator-3 and the \(\mathbb{R}^{63}\) Double Description abort; 1807.10296; 2305.17287 \(2n^2+3n\); 2510.07540 / Res. Math. Sci. 13:55; 2602.22336; 2307.16034 / PRA 112, 042602; 2410.23734 \(\Lambda_n^\ell\); 2110.11631 / Quantum 7, 979; 2110.12318 / Quantum 8, 1323; “22320” and “8 orbits”; “Lambda polytope” face / magic-state tensor power / reserve rigidity; CNC update-rule predecessors.

**Extracts actually opened:** ar5iv pattern hits on 2104.05822, 2312.10734, and 2410.23734v2; the Rinton PDF header for the erratum; the published ozr21 PDF sentence with 22,320 vertices. No full ar5iv HTML and no PDF body beyond those windows.

**Not done:** no `verify.py` run, no shell, no git, no file edits, no subagents, no DOI resolution for 10.5281/zenodo.24992204, no check that `github.com/Quantyra/magic-state-reserve-rigidity/tree/v1.0.0` exists. Finite \(\mathbb{Q}(\sqrt{2})\) counts (13/6/8, 89/28/176, rank 24/63, orbit sizes, odd primes \(\{3,7,11\}\) in 104 vertices, Table 1 ranks, the feasible square) are taken as claims whose executable check belongs to the other lens.

**Limitation.** A search that returns nothing does not show these face theorems are new. The analytic all-\(m\), all-\(n\), and all-\(j\) arguments were checked only on the identities and quantifiers above, not by an independent computer enumeration.
