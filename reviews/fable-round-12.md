> Provider-native AI review. Local workspace paths are redacted; scientific text and verdict are preserved verbatim. Original-byte SHA-256 and runtime metadata are recorded in `review-evidence.json`. Reviewer notes require disposition and are not additional manuscript claims.

# Round-12 review, PROOFS AND QUANTIFIERS lens (Claude Fable 5.2): `magic-state-reserve-rigidity`

## Verdict: `GO-WITH-NOTES`

Every analytic proof step in Theorems 1–3 checks out line by line; I found no BLOCKER or MAJOR. The notes are three MINOR wording/correspondence issues and seven NOTEs. This verdict covers my lens only: I did **not** execute `verify.py`, so the enumerated counts rest on the AGY lens, and citation accuracy rests on the Grok lens.

## Findings

1. **MINOR — the "box-redundancy" check is dead code, and the label is wrong.**
   - Where: `manuscript.tex:92` and `:252` (claim); `verify.py:395-406` (check).
   - Every box functional is itself a dephased pure-stabilizer functional, so `if c_box in moms_set: continue` (`verify.py:400`) always fires and the assertion at `:406` never runs.
   - Witnesses: `|±>|0..0>` gives `±e_r/√2`; `|Ψ^±>|0>` gives `±e_ij`; GHZ (stabilizers XXX, −XYY, −YXY, −YYX) and its `Z_1` image give `∓e_123/√2`.
   - The box is also not redundant: at m=2 the faces `x_12=±1` are two of the six facets.
   - Soundness is unaffected: the box is analytically valid, and neither the tight-rank check nor the 1-skeleton certificate uses it.
   - Fix: replace the block with `assert c_box in moms_set` for all box functionals, and reword "box-redundancy" to "box validity (each box inequality is itself a stabilizer functional)".

2. **MINOR — "vanish identically on φ^⊥" overstates what is proved.**
   - Where: `README.md:8`; `.zenodo.json:5` ("orthogonal complements killed identically"); `manuscript.tex:137` and `:148`; `verify.py:755`.
   - What is proved is that the compression vanishes: `<ψ|Y_+|ψ>=0` for all `ψ⊥φ`. The operator itself does not vanish there, since `Y_+|η> = ‖η‖²|φ>`, and Theorem 3(2) shows `η≠0` occurs.
   - The manuscript's context ("both quadratic forms vanish") rescues it; the wrappers have no such context.
   - Fix: say "have vanishing compression to φ^⊥ (resp. (φ^σ)^⊥)" in the README and Zenodo description.

3. **MINOR — Theorem 1(3) leaves the data-register input implicit.**
   - Where: `manuscript.tex:79` (statement) and `:104` ("Reaching the root yields D_A(O_C)=O_C").
   - `O_C` acts on the m reserve qubits, but the induction builds `E_root` on data ⊗ reserve. The contraction `O_C = <0^n|E_root|0^n>` is never stated.
   - Both `D_A(O_C)=O_C` and `σ(O_C)=O_C` survive only because the data input is a σ-fixed stabilizer state.
   - Fix: add "data register initialized in `|0^n>`" to the statement and one clause on the contraction to the proof.

4. **NOTE — exact checks of Theorems 2 and 3 are n=1 only.**
   - `dephased_rows` asserts `n_data in (0,1)` (`verify.py:252`).
   - Not exercised by any exact check: the spanning argument for `Herm(|0^n>^⊥)` (trivial at n=1), an entangling `U`, the `T = S T†` rewrite, `ρ_c`, and inequality (eq:cross-bound) itself.
   - The only n=2 check is the 8-qubit float projection, with product `U` and k=1.
   - `manuscript.tex:252` and `README.md:29` disclose this accurately, so there is no overclaim.
   - Optional strengthening: at n=2, m=3 with an entangling `U`, check that the proof's own witness family (`|d><d|⊗Π_{ij,u}` and `ψ_{ξ,r}`) already has rank `4^n·2^m − (2^{n+2}−2) = 114`. That is cheap and tests steps (b)–(c) without enumerating 5-qubit stabilizer states.

5. **NOTE — "rank 14/15" at m=4 is computed in different coordinates.**
   - Where: `manuscript.tex:78` versus `verify.py:679`.
   - The code computes rank 14 of the homogeneous functionals in 16 `q_a`-coordinates. This equals rank 14/15 in moment coordinates because the affine system is consistent (`x_S≡1` solves it). A one-line comment would suffice.

6. **NOTE — "{3,7,11} in 104 vertices" is a union.**
   - Where: `manuscript.tex:37`, `:67`; `verify.py:630-639`.
   - The code checks the union of non-dyadic denominators over orbit representatives, and counts vertices in orbits with any such denominator. It does not check that each vertex carries all three primes. Suggest "collectively carry".

7. **NOTE — sharpness of `m≥k+1` rests on one witness.**
   - Where: `manuscript.tex:235-243`.
   - The single witness (m,k)=(3,3) at n=1 is enough for "cannot be dropped", and the self-referential argument at `:238` (T-count ≤2 would force dimension 6) is valid. Tightness for general k is neither claimed nor shown.

8. **NOTE — operational paragraph (`manuscript.tex:247`).**
   - "Total magic register ≈ 2K" is really `2K + O(n+log(1/δ))`.
   - "Conditional on any gadget outcome record the … ensemble averages to …" relies on the ZOR update rule (Λ closed under Clifford and Pauli-measurement updates, outcome statistics linear). Cite [zor20] at that point.

9. **NOTE — citation claims I could not check (for the Grok lens).**
   - `[io23]` is cited three times (`manuscript.tex:45`, `:66`, `:249`) for "Double Description on full Λ_3 aborts under an intermediate-vertex explosion", and for denominator-3 coordinates. From memory, that paper's abstract concerns only Λ_2; I could not confirm either statement.
   - "Subsequent work reported the 22,320 vertices (8 orbits)" is attributed to `[ozr21]` (`:45`, `:66`). My recollection is that this count first appears in `[zor20]`.
   - Both are from memory with no lookup; please confirm exact wording and origin.

10. **NOTE — wrapper items not checkable from the packet.**
    - DOI `10.5281/zenodo.24992204`, the `v1.0.0` tag URL, the "~1–2 minutes" runtime (`README.md:13`), and the existence of `manuscript.pdf`.
    - Everything else in `README.md`, `CITATION.cff` and `.zenodo.json` matches the manuscript: title, author, ORCID, date, all numbers, hypotheses `m≥max(3,k+1)` and `m≥max(3,k+2j)`, 13 arXiv identifiers against 14 bibliography entries (the erratum has none), disclaimers, and `LICENSE` (present, CC BY 4.0).
    - `SOURCE_DATE_EPOCH=1796688000` is 2026-12-08 00:00 UTC, as intended.
    - Apart from finding 2, I found no overclaims.

## What I verified by hand (all correct)

| Item | Result |
|---|---|
| Setup (`manuscript.tex:47-57`) | `A = e^{-iπ/4}SX`, `A²=I`, `AXA=Y`, `AZA=−Z`; `ρ_± = (I±A)/2`. σ commutes with conjugation, fixes stabilizer projectors and Clifford channels, `ρ_+↔ρ_-`, `T→ZT`, `T†→ZT†`. |
| Outer box (`:88-92`) | Bell projector formula; `D_A` images; three-qubit parity mixture `(I ± A_ijr/√2)/8`; even-parity averaging identity. |
| m=2 geometry | Re-derived independently: 13 functionals (9 product + 4 entangled), 6 facets, 8 vertices, one `B_2` orbit, `F_2` a 1×3 rectangle with the coded vertices, one binding functional. `γ_2^prod = 3√2/4` agrees with the rectangle. |
| m=3 binding data | 3 pairs × 2 Bell-type × 6 states = 36 binding states; 9 distinct dephased functionals of rank 6; Pauli rank of that family exactly 24 (each of the last nine weight-3 vectors has a private coordinate). That there are no other binding states is by enumeration only. |
| Theorem 1(2) | Singlet identity; `det M = 1/√2`; the three-transposition sign flip; `p_- = σ(p_+)`; `Z^{⊗m}` symmetry; the min formula; `γ_m>1`; `γ_m ≤ γ^prod` and both closed forms; `γ_3^prod = 5√2/7`, `γ_4^prod = 17√2/24`. |
| Theorem 1(3) | All four Kraus operators including the `S^b` correction; the off-diagonal cancellation; the backward induction; Markov step and both edge cases (`c_v>1`, `δ<γ_m−1`). |
| Theorem 2 (a)–(d) | Binding preserved under `D_A`; mixed-string elimination, including `ρ_c`; `T = ST†`; both CNOT pullback identities; the `b_+ ≠ 1−b_+` elimination (determinant `1/√2`); both spanning identities; `\|α−β\| ≤ γ_m`; converse; injective parameter count `2^{n+2}−2`; relative-interior argument for affine dimension `2^{n+2}−3`. |
| Theorem 3(1) | Clifford preparation of both test states; `z = −i(1+√2)`, `h_+/h_- = 1/z`; `C = 2^{-(k+s+1)/2}`; cancellation via `α+β=1`; `z^{±j}` rewrite; the elimination to `1/(2(R−R^{-1}))`; the `‖η‖` bound. |
| Theorem 3(2),(3) | `(1+√2)^{-3} = 5√2−7`; the upper side of the square follows from a three-ratio-qubit test state. `σ(O_+)=O_-`; Cauchy–Schwarz bound; `\|p\|=1` case; `2j = O(n+log(1/δ))`. |
| Table 1 | Row (m=2, k=1) re-derived: 8 independent constraints, dimension 8. Rows (2,0), (3,3), (3,5) are consistent with the mechanism but not fully derived. |
| `verify.py` logic | Pauli phase rule, Walsh transform and `√2` weights, DD adjacency test, the 1-skeleton certificate (its argument is sound and independent of the box), the rigid-family basis check (`:756-773`), the slice check (`:796-817`), and Lagrangian counts 15/135/2295. Every literal constant is compared against a computed quantity; I found no hardcoded bypass. |

## Scope, operations and limitations

- **Performed:** a read-only audit of the supplied packet, plus `Read` of `verify.py`, `manuscript.tex` and `LICENSE` in the frozen copy for line numbers. The frozen text matched the packet on visual comparison; I computed no hashes.
- **Not performed:** I did not execute `verify.py` or any shell command, did not compile the LaTeX, did no web or literature lookup, and used no subagents. I wrote no files and made no git or external actions.
- **Consequence:** everything that exists only as an assertion in `verify.py` is unconfirmed by me, though structurally plausible:
  - the m=3 polytope data: 89 functionals, 28 facets, 176 vertices, 8 orbits and their sizes, the denominators;
  - 1076 binding states and 88 binding functionals at m=4;
  - attainment of `γ_3` and `γ_4`;
  - Table 1 ranks other than the one row I re-derived;
  - feasibility of the square's corners;
  - the float checks.
- Ordinary BPP versus BQP remains open, and nothing in this preprint bears on it. This review is an informal AI audit, not formal verification or peer review.
