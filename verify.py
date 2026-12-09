"""Self-contained exact verification for:
  "Reserve Rigidity of Magic-State Lambda-Polytopes under Adaptive Clifford-Gadget Computation"

Run with: python -B -W error verify.py
Uses only the Python standard library. Exact arithmetic over Q, Q(sqrt(2)), and
Q(zeta_8) is used for all polytope Double Description enumerations, independent
1-skeleton edge-shooting completeness certificates (m=2,3), static and dynamic
binding-face ranks (across all 60, 1,080, and 36,720 stabilizer states), exact
odd-prime denominators, exact T-gadget Kraus dephasing cancellation, and the
exact cross-term feasibility square. Floating-point checks are restricted to
the explicit 4-qubit (n=1, k=1, j=1, s=0) and 8-qubit (n=2, x=11, k=1, j=2, s=1)
Clifford test-state projections and the quadratic-form cross-term test identity
(checked to < 1e-12 across 400 random trials at j=1,2).
"""

import cmath
from fractions import Fraction
import itertools
import math
import random

F0 = Fraction(0)
F1 = Fraction(1)
Q0 = (F0, F0)
Q1 = (F1, F0)
Q_SQRT2 = (F0, F1)
HALF = Fraction(1, 2)


# ---------------------------------------------------------------------------
# Exact arithmetic in Q(sqrt(2)) = {a + b*sqrt(2) : a, b in Q}
# ---------------------------------------------------------------------------

def q_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def q_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def q_neg(x):
    return (-x[0], -x[1])


def q_mul(x, y):
    return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def q_inv(x):
    d = x[0] * x[0] - 2 * x[1] * x[1]
    return (x[0] / d, -x[1] / d)


def q_div(x, y):
    return q_mul(x, q_inv(y))


def q_sign(x):
    a, b = x
    if a == 0 and b == 0:
        return 0
    if a >= 0 and b >= 0:
        return 1
    if a <= 0 and b <= 0:
        return -1
    diff = a * a - 2 * b * b
    if diff == 0:
        return 0
    return (1 if a > 0 else -1) if diff > 0 else (1 if b > 0 else -1)


def q_dot(u, v):
    acc = Q0
    for a, b in zip(u, v):
        if a != Q0 and b != Q0:
            acc = q_add(acc, q_mul(a, b))
    return acc


def rank_q_sqrt2(rows):
    pivots = {}
    for row in rows:
        vec = {i: (Fraction(v[0]), Fraction(v[1])) for i, v in enumerate(row) if v != (0, 0)}
        while vec:
            lead = min(vec)
            if lead not in pivots:
                inv = q_inv(vec[lead])
                pivots[lead] = {i: q_mul(v, inv) for i, v in vec.items()}
                break
            f = vec[lead]
            for i, v in pivots[lead].items():
                nv = q_sub(vec.get(i, Q0), q_mul(f, v))
                if nv == Q0:
                    vec.pop(i, None)
                else:
                    vec[i] = nv
    return len(pivots)


def rank_rational(rows):
    pivots = {}
    for row in rows:
        vec = {i: Fraction(v) for i, v in row.items() if v}
        while vec:
            lead = min(vec)
            if lead not in pivots:
                inv = F1 / vec[lead]
                pivots[lead] = {i: v * inv for i, v in vec.items()}
                break
            f = vec[lead]
            for i, v in pivots[lead].items():
                nv = vec.get(i, F0) - f * v
                if nv == 0:
                    vec.pop(i, None)
                else:
                    vec[i] = nv
    return len(pivots)


# ---------------------------------------------------------------------------
# Exact Q(zeta_8) amplitudes for single-qubit Clifford+T states
# ---------------------------------------------------------------------------

Z_ZERO = (F0, F0, F0, F0)
Z_ONE = (F1, F0, F0, F0)
Z_W = (F0, F1, F0, F0)
Z_INV_SQRT2 = (F0, HALF, F0, -HALF)


def z_add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def z_neg(a):
    return tuple(-x for x in a)


def z_mul(a, b):
    out = [F0, F0, F0, F0]
    for i in range(4):
        if a[i]:
            for j in range(4):
                if b[j]:
                    k = i + j
                    if k >= 4:
                        out[k - 4] -= a[i] * b[j]
                    else:
                        out[k] += a[i] * b[j]
    return tuple(out)


def z_conj(a):
    return (a[0], -a[3], -a[2], -a[1])


def prepare_1q(gates):
    st = [Z_ONE, Z_ZERO]
    for g in gates:
        if g == "H":
            a, b = st
            st = [z_mul(Z_INV_SQRT2, z_add(a, b)), z_mul(Z_INV_SQRT2, z_add(a, z_neg(b)))]
        elif g == "T":
            st = [st[0], z_mul(Z_W, st[1])]
        else:
            raise ValueError(g)
    return st


def pauli_exp_1q(state):
    """Return [<I>, <X>, <Y>, <Z>] as exact Q(sqrt(2)) pairs."""
    a, b = state
    ac, bc = z_conj(a), z_conj(b)
    # <I> = |a|^2 + |b|^2, <Z> = |a|^2 - |b|^2
    # <X> = a^* b + b^* a, <Y> = -i a^* b + i b^* a
    z_i = (F0, F0, F1, F0)
    aa = z_mul(ac, a)
    bb = z_mul(bc, b)
    ab = z_mul(ac, b)
    ba = z_mul(bc, a)
    vals = [
        z_add(aa, bb),
        z_add(ab, ba),
        z_add(z_neg(z_mul(z_i, ab)), z_mul(z_i, ba)),
        z_add(aa, z_neg(bb)),
    ]
    out = []
    for v in vals:
        assert v[2] == 0 and v[1] == -v[3]  # real in Q(sqrt(2)) = c0 + c1*sqrt(2)
        out.append((v[0], v[1]))
    return out


# ---------------------------------------------------------------------------
# Stabilizer state enumeration via maximal isotropic (Lagrangian) subspaces
# ---------------------------------------------------------------------------

def lagrangian_bases(n):
    mask = (1 << n) - 1

    def commute(a, b):
        return (((a & mask) & (b >> n)).bit_count() + ((a >> n) & (b & mask)).bit_count()) % 2 == 0

    seen = {}
    nonzero = list(range(1, 1 << (2 * n)))

    def extend(basis, cur_span, start_idx):
        if len(basis) == n:
            key = frozenset(cur_span)
            if key not in seen:
                seen[key] = tuple(basis)
            return
        for idx in range(start_idx, len(nonzero)):
            v = nonzero[idx]
            if v in cur_span:
                continue
            if all(commute(v, g) for g in basis):
                extend(basis + [v], cur_span | {u ^ v for u in cur_span}, idx + 1)

    extend([], {0}, 0)
    return list(seen.values())


def stabilizer_states(n, bases=None):
    mask = (1 << n) - 1

    def phase_exp(a, b):
        xa, za, xb, zb = a & mask, a >> n, b & mask, b >> n
        return ((xa & za).bit_count() + (xb & zb).bit_count()
                + 2 * (za & xb).bit_count() - ((xa ^ xb) & (za ^ zb)).bit_count()) % 4

    if bases is None:
        bases = lagrangian_bases(n)
    for basis in bases:
        for signs in range(1 << n):
            elems = [(0, 0)]
            for i, g in enumerate(basis):
                gph = 2 if (signs >> i) & 1 else 0
                new = []
                for v, ph in elems:
                    ph2 = (ph + gph + phase_exp(v, g)) % 4
                    assert ph2 in (0, 2)
                    new.append((v ^ g, ph2))
                elems += new
            yield {v: (1 if ph == 0 else -1) for v, ph in elems}


def dephased_rows(n_data, m, bases=None):
    """Yield (pauli_dict, rows) for all stabilizer states on n_data + m qubits.
    rows[d][neg] = (p, q) represents 2^m * 2^ceil(m/2) * Tr(sigma * (P_d (x) rho_a)).
    """
    assert n_data in (0, 1), "dephased_rows supports n_data in {0, 1}"
    n = n_data + m
    nmask = (1 << n) - 1
    rmask = (1 << m) - 1
    size = 1 << m
    half_up = (m + 1) // 2
    popc = [i.bit_count() for i in range(size)]
    weight = [1 << (half_up - (s + 1) // 2) for s in range(m + 1)]
    n_d = 4 ** n_data
    for coef in stabilizer_states(n, bases):
        p_arr = [[0] * size for _ in range(n_d)]
        q_arr = [[0] * size for _ in range(n_d)]
        for v, c in coef.items():
            x, z = v & nmask, v >> n
            xr, zr = (x >> n_data) & rmask, (z >> n_data) & rmask
            if zr & ~xr:
                continue
            if n_data:
                xd, zd = x & 1, z & 1
                d = (1 if not zd else 2) if xd else (3 if zd else 0)
            else:
                d = 0
            s = popc[xr]
            if s % 2 == 0:
                p_arr[d][xr] += c * weight[s]
            else:
                q_arr[d][xr] += c * weight[s]
        for arr in p_arr + q_arr:
            bit = 1
            while bit < size:
                for i in range(size):
                    if not (i & bit):
                        a, b = arr[i], arr[i | bit]
                        arr[i], arr[i | bit] = a + b, a - b
                bit <<= 1
        yield coef, [[(p_arr[d][neg], q_arr[d][neg]) for neg in range(size)] for d in range(n_d)]


# ---------------------------------------------------------------------------
# Exact Q(sqrt(2)) Double Description for Lambda_t^diag (t = 2, 3)
# ---------------------------------------------------------------------------

def a_moments_from_stabilizers(t, bases):
    """Return (total_states, sorted unique A-moment vectors in Q(sqrt(2))^{2^t - 1})."""
    mask = (1 << t) - 1
    size = 1 << t
    inv_sq2_pows = [Q1]
    for s in range(1, t + 1):
        inv_sq2_pows.append(q_mul(inv_sq2_pows[-1], (F0, HALF)))
    moms = set()
    tot = 0
    for coef in stabilizer_states(t, bases):
        tot += 1
        # A-moment m_S = Tr(sigma * prod_{j in S} A_j) = 2^{-|S|/2} sum_{P in {X,Y}^S} Tr(sigma * P)
        # In our encoding, v = x | (z << t) has P in {X,Y}^S iff x == S and (z & ~x) == 0.
        sums = [0] * size
        for v, c in coef.items():
            x, z = v & mask, v >> t
            if (z & ~x) == 0:
                sums[x] += c
        vec = tuple(q_mul((Fraction(sums[S]), F0), inv_sq2_pows[S.bit_count()]) for S in range(1, size))
        moms.add(vec)
    return tot, sorted(moms)


def double_description_exact(t, moms, presort=True):
    dim = (1 << t) - 1
    bounds = [Q1 if (m.bit_count() % 2 == 0) else Q_SQRT2 for m in range(1, dim + 1)]
    box_ineqs = []
    for j in range(dim):
        inv_b = q_inv(bounds[j])
        box_ineqs.append(tuple(inv_b if k == j else Q0 for k in range(dim)))
        box_ineqs.append(tuple(q_neg(inv_b) if k == j else Q0 for k in range(dim)))

    verts = []
    zeros = []
    for bits in range(1 << dim):
        v = tuple(bounds[j] if ((bits >> j) & 1) else q_neg(bounds[j]) for j in range(dim))
        zmask = 0
        for j in range(dim):
            zmask |= (1 << (2 * j + 1)) if ((bits >> j) & 1) else (1 << (2 * j))
        verts.append(v)
        zeros.append(zmask)

    seen_ineq = set(box_ineqs)
    seen_ineq.add(tuple(Q0 for _ in range(dim)))
    extra = [m for m in moms if m not in seen_ineq]
    if presort:
        extra.sort(key=lambda m: -sum(x[0] * x[0] + 2 * x[1] * x[1] for x in m))

    n_ineqs = len(box_ineqs)
    for m in extra:
        ineq_bit = 1 << n_ineqs
        n_ineqs += 1
        vals, pos_idx, neg_idx, zero_idx = [], [], [], []
        for idx, v in enumerate(verts):
            val = q_add(Q1, q_dot(m, v))
            vals.append(val)
            sg = q_sign(val)
            if sg > 0:
                pos_idx.append(idx)
            elif sg < 0:
                neg_idx.append(idx)
            else:
                zero_idx.append(idx)
        if not neg_idx:
            for idx in zero_idx:
                zeros[idx] |= ineq_bit
            continue

        new_verts = [verts[i] for i in pos_idx] + [verts[i] for i in zero_idx]
        new_zeros = [zeros[i] for i in pos_idx] + [zeros[i] | ineq_bit for i in zero_idx]
        all_z = zeros
        n_v = len(verts)
        for pi in pos_idx:
            zp, vp = all_z[pi], vals[pi]
            for ni in neg_idx:
                common = zp & all_z[ni]
                if common.bit_count() < dim - 1:
                    continue
                if any(k != pi and k != ni and (common & all_z[k]) == common for k in range(n_v)):
                    continue
                vn = vals[ni]
                denom = q_sub(vp, vn)
                wp = q_div(q_neg(vn), denom)
                wn = q_div(vp, denom)
                v_new = tuple(q_add(q_mul(wp, verts[pi][k]), q_mul(wn, verts[ni][k])) for k in range(dim))
                new_verts.append(v_new)
                new_zeros.append(common | ineq_bit)
        verts, zeros = new_verts, new_zeros

    # Verify vertex uniqueness, feasibility, tight rank == dim, and box redundancy
    assert len(set(verts)) == len(verts)
    for v in verts:
        tight = []
        for m in moms:
            val = q_add(Q1, q_dot(m, v))
            sg = q_sign(val)
            assert sg >= 0
            if sg == 0:
                tight.append(m)
        assert rank_q_sqrt2(tight) == dim
    moms_set = set(moms)
    for i in range(dim):
        S = i + 1
        bound = Q1 if (S.bit_count() % 2 == 0) else Q_SQRT2
        for sgn in (1, -1):
            c_box = tuple((q_div((Fraction(sgn), F0), bound) if j == i else Q0) for j in range(dim))
            if c_box in moms_set:
                continue
            tight_box = [v for v in verts if q_add(Q1, q_dot(c_box, v)) == Q0]
            if len(tight_box) >= dim:
                base = tight_box[0]
                diffs = [[q_sub(u[j], base[j]) for j in range(dim)] for u in tight_box[1:]]
                assert rank_q_sqrt2(diffs) < dim - 1
    return verts


def classify_bt_orbits(t, verts):
    from itertools import permutations
    dim = (1 << t) - 1
    perms = list(permutations(range(t)))
    orbits = {}
    for v in verts:
        canon = None
        for perm in perms:
            for sgn_mask in range(1 << t):
                img = []
                for S in range(1, dim + 1):
                    mapped = 0
                    sign = 1
                    for j in range(t):
                        if (S >> j) & 1:
                            mapped |= 1 << perm[j]
                            if (sgn_mask >> j) & 1:
                                sign = -sign
                    val = v[mapped - 1]
                    img.append(val if sign == 1 else q_neg(val))
                img = tuple(img)
                if canon is None or img < canon:
                    canon = img
        orbits.setdefault(canon, []).append(v)
    return orbits


# ---------------------------------------------------------------------------
# Theorem 1: Static Lambda_t^diag DD (t=2,3), full Lambda_3 dim 39, all-t gamma_t
# ---------------------------------------------------------------------------

def count_minimal_facets(m, moms, verts):
    """Count distinct non-redundant facets (tight on a (dim-1)-dimensional face)."""
    dim = (1 << m) - 1
    nonred = 0
    for c in moms:
        if all(x == Q0 for x in c):
            continue
        tight_verts = [v for v in verts if q_add(Q1, q_dot(c, v)) == Q0]
        if len(tight_verts) >= dim:
            base = tight_verts[0]
            diffs = [[q_sub(u[i], base[i]) for i in range(dim)] for u in tight_verts[1:]]
            if rank_q_sqrt2(diffs) == dim - 1:
                nonred += 1
    return nonred


def nullspace_1d_q_sqrt2(rows, dim):
    """Return a nonzero vector in ker(rows) over Q(sqrt(2)) iff rank == dim - 1, else None."""
    mat = [list(r) for r in rows]
    pivots = []
    r = 0
    for c in range(dim):
        piv = None
        for i in range(r, len(mat)):
            if mat[i][c] != Q0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv = q_div(Q1, mat[r][c])
        mat[r] = [q_mul(x, inv) for x in mat[r]]
        for i in range(len(mat)):
            if i != r and mat[i][c] != Q0:
                fac = mat[i][c]
                mat[i] = [q_sub(mat[i][j], q_mul(fac, mat[r][j])) for j in range(dim)]
        pivots.append(c)
        r += 1
    if r != dim - 1:
        return None
    free_c = [c for c in range(dim) if c not in pivots][0]
    vec = [Q0] * dim
    vec[free_c] = Q1
    for row_idx, pc in enumerate(pivots):
        vec[pc] = q_neg(mat[row_idx][free_c])
    return tuple(vec)


def certify_1skeleton_completeness(t, moms, verts):
    """Algorithm-independent exact Q(sqrt(2)) 1-skeleton completeness proof.

    Verifies B_t-invariance of both moms and verts, extracts minimal facets F,
    enumerates ALL extreme rays of the tangent cone at one representative per
    B_t-orbit directly via C(|T(v)|, dim-1) nullspaces (without Double
    Description), shoots each ray to the first blocking facet in F, and asserts
    every landing point lies in verts (and every vertex satisfies all moms).
    By connectedness of the 1-skeleton of a bounded convex polytope, this
    certifies P_M = P_F = conv(verts) and Vert(P_M) = verts.
    """
    dim = (1 << t) - 1
    vset = set(verts)
    mset = set(moms)
    for v in verts:
        for c in moms:
            assert q_sign(q_add(Q1, q_dot(c, v))) >= 0
    masks = list(range(1, 1 << t))
    for perm in itertools.permutations(range(t)):
        for signs in range(1 << t):
            mp = []
            for m in masks:
                nm, sg = 0, 1
                for i in range(t):
                    if (m >> i) & 1:
                        nm |= 1 << perm[i]
                        if (signs >> i) & 1:
                            sg = -sg
                mp.append((nm - 1, sg))
            for c in moms:
                nc = tuple(c[idx] if sg == 1 else q_neg(c[idx]) for idx, sg in mp)
                assert nc in mset
            for v in verts:
                nv = tuple(v[idx] if sg == 1 else q_neg(v[idx]) for idx, sg in mp)
                assert nv in vset
    facets = []
    for c in moms:
        if all(x == Q0 for x in c):
            continue
        tv = [v for v in verts if q_add(Q1, q_dot(c, v)) == Q0]
        if len(tv) >= dim and rank_q_sqrt2([[q_sub(u[i], tv[0][i]) for i in range(dim)] for u in tv[1:]]) == dim - 1:
            facets.append(c)
    orbits = classify_bt_orbits(t, verts)
    total_rays = 0
    for rep in orbits:
        tight = [c for c in facets if q_add(Q1, q_dot(c, rep)) == Q0]
        nontight = [c for c in facets if q_add(Q1, q_dot(c, rep)) != Q0]
        assert rank_q_sqrt2(tight) == dim
        seen_rays = set()
        for sub in itertools.combinations(tight, dim - 1):
            rvec = nullspace_1d_q_sqrt2(sub, dim)
            if rvec is None:
                continue
            signs_t = [q_sign(q_dot(c, rvec)) for c in tight]
            if all(s >= 0 for s in signs_t):
                ray = rvec
            elif all(s <= 0 for s in signs_t):
                ray = tuple(q_neg(x) for x in rvec)
            else:
                continue
            for x in ray:
                if x != Q0:
                    scale = x if q_sign(x) > 0 else q_neg(x)
                    ray = tuple(q_div(y, scale) for y in ray)
                    break
            if ray in seen_rays:
                continue
            seen_rays.add(ray)
            best_t = None
            for c in nontight:
                denom = q_dot(c, ray)
                if q_sign(denom) < 0:
                    num = q_add(Q1, q_dot(c, rep))
                    step = q_div(num, q_neg(denom))
                    if best_t is None or q_sign(q_sub(step, best_t)) < 0:
                        best_t = step
            assert best_t is not None and q_sign(best_t) > 0
            nxt = tuple(q_add(rep[i], q_mul(best_t, ray[i])) for i in range(dim))
            assert nxt in vset
        total_rays += len(seen_rays)
    return len(facets), total_rays


def check_theorem_1(bases2, bases3, bases4):
    # t = 2 exact DD
    tot2, moms2 = a_moments_from_stabilizers(2, bases2)
    assert tot2 == 60 and len(moms2) == 13
    assert (Q0, Q0, Q0) in moms2  # trivial zero functional
    verts2 = double_description_exact(2, moms2)
    verts2_rev = double_description_exact(2, list(reversed(moms2)), presort=False)
    assert set(verts2) == set(verts2_rev)
    orbits2 = classify_bt_orbits(2, verts2)
    assert len(verts2) == 8 and len(orbits2) == 1
    facets2 = count_minimal_facets(2, moms2, verts2)
    assert facets2 == 6
    f2_cert, rays2 = certify_1skeleton_completeness(2, moms2, verts2)
    assert f2_cert == 6 and rays2 == 3
    # Verify combinatorial cube at m=2 (6 facets each with 4 vertices; 8 vertices each on 3 facets)
    nonred2 = []
    for c in moms2:
        if all(x == Q0 for x in c):
            continue
        tv = [v for v in verts2 if q_add(Q1, q_dot(c, v)) == Q0]
        if len(tv) >= 3 and rank_q_sqrt2([[q_sub(u[i], tv[0][i]) for i in range(3)] for u in tv[1:]]) == 2:
            assert len(tv) == 4
            nonred2.append(c)
    assert len(nonred2) == 6
    for v in verts2:
        assert sum(1 for c in nonred2 if q_add(Q1, q_dot(c, v)) == Q0) == 3
    ones2 = (Q1, Q1, Q1)
    bind2 = [m for m in moms2 if q_add(Q1, q_dot(m, ones2)) == Q0]
    assert len(bind2) == 1 and rank_q_sqrt2(bind2) == 1  # dim F_2 = 2
    f2_verts = [v for v in verts2 if v[2] == Q1]
    assert len(f2_verts) == 4
    # Verify exact 1 x 3 rectangle coordinates of F_2: +-(sqrt2, sqrt2/2, 1) and +-(sqrt2/2, sqrt2, 1)
    h_s2 = (F0, HALF)
    expected_f2 = {
        (Q_SQRT2, h_s2, Q1), (h_s2, Q_SQRT2, Q1),
        (q_neg(h_s2), q_neg(Q_SQRT2), Q1), (q_neg(Q_SQRT2), q_neg(h_s2), Q1),
    }
    assert set(f2_verts) == expected_f2
    e1 = tuple(q_sub(a, b) for a, b in zip((h_s2, Q_SQRT2, Q1), (Q_SQRT2, h_s2, Q1)))
    e2 = tuple(q_sub(a, b) for a, b in zip((q_neg(Q_SQRT2), q_neg(h_s2), Q1), (h_s2, Q_SQRT2, Q1)))
    assert q_dot(e1, e2) == Q0 and q_dot(e1, e1) == Q1 and q_dot(e2, e2) == (Fraction(9), F0)

    # t = 3 exact DD (plus independent reversed-order insertion cross-check)
    tot3, moms3 = a_moments_from_stabilizers(3, bases3)
    assert tot3 == 1080 and len(moms3) == 89
    assert (Q0,) * 7 in moms3  # trivial zero functional
    verts3 = double_description_exact(3, moms3)
    verts3_rev = double_description_exact(3, list(reversed(moms3)), presort=False)
    assert set(verts3) == set(verts3_rev)
    orbits3 = classify_bt_orbits(3, verts3)
    orbit_sizes = sorted(len(m) for m in orbits3.values())
    assert len(verts3) == 176 and len(orbits3) == 8
    assert orbit_sizes == [8, 12, 12, 24, 24, 24, 24, 48]
    facets3 = count_minimal_facets(3, moms3, verts3)
    assert facets3 == 28
    f3_cert, rays3 = certify_1skeleton_completeness(3, moms3, verts3)
    assert f3_cert == 28 and rays3 == 104

    denoms = set()
    odd_orbits = odd_verts = 0
    for rep, mems in orbits3.items():
        ds = {x[0].denominator for x in rep} | {x[1].denominator for x in rep}
        denoms |= ds
        if any((d & (d - 1)) != 0 for d in ds):
            odd_orbits += 1
            odd_verts += len(mems)
    assert {d for d in denoms if (d & (d - 1)) != 0} == {3, 7, 11}
    assert odd_orbits == 4 and odd_verts == 104

    ones3 = tuple(Q1 for _ in range(7))
    bind3 = [m for m in moms3 if q_add(Q1, q_dot(m, ones3)) == Q0]
    assert len(bind3) == 9 and rank_q_sqrt2(bind3) == 6  # dim F_3 = 1
    f3_verts = [v for v in verts3 if all(q_add(Q1, q_dot(m, v)) == Q0 for m in bind3)]
    assert len(f3_verts) == 2
    g3_exact = (F0, Fraction(5, 7))
    for v in f3_verts:
        assert v[2] == Q1 and v[4] == Q1 and v[5] == Q1
        assert v[0] in (g3_exact, q_neg(g3_exact))
        assert v[1] == v[0] and v[3] == v[0] and v[6] == v[0]

    # Independent check of full Lambda_3 binding face (dim = 63 - 24 = 39) & t = 3, 4 gamma_t
    def static_binding(t, bases):
        size = 1 << t
        n_bind = 0
        distinct = set()
        full_rows = []
        g_sq = None
        for coef, rows in dephased_rows(0, t, bases):
            row = rows[0]
            p, q = row[0]
            assert p >= 0 and p * p >= 2 * q * q
            assert row[size - 1] == (p, -q)
            if p == 0 and q == 0:
                n_bind += 1
                distinct.add(tuple(row))
                full_rows.append({v: c for v, c in coef.items() if v})
            elif q != 0:
                g2 = Fraction(p * p, 2 * q * q)
                g_sq = g2 if g_sq is None else min(g_sq, g2)
        return n_bind, distinct, full_rows, g_sq

    n3, d3, full3, g3_sq = static_binding(3, bases3)
    assert (n3, len(d3)) == (36, 9) and rank_q_sqrt2(d3) == 6 and g3_sq == Fraction(50, 49)
    rk_full3 = rank_rational(full3)
    assert rk_full3 == 24  # minimal face in full Lambda_3 has dimension 63 - 24 = 39

    n4, d4, _, g4_sq = static_binding(4, bases4)
    assert (n4, len(d4)) == (1076, 88) and rank_q_sqrt2(d4) == 14 and g4_sq == Fraction(289, 288)
    # Verify exact Pell formula gamma_t^prod = ((1+1/sqrt2)^t + (1-1/sqrt2)^t) / ((1+1/sqrt2)^t - (1-1/sqrt2)^t)
    # Using exact Q(sqrt(2)): u = 1 + 1/sqrt2, v = 1 - 1/sqrt2
    u, v = (F1, HALF), (F1, -HALF)
    up, vp = Q1, Q1
    for t in range(1, 5):
        up, vp = q_mul(up, u), q_mul(vp, v)
        gp = q_div(q_add(up, vp), q_sub(up, vp))
        if t == 3:
            assert gp == (F0, Fraction(5, 7))
            assert q_mul(gp, gp) == (g3_sq, F0)
        elif t == 4:
            assert gp == (F0, Fraction(17, 24))
            assert q_mul(gp, gp) == (g4_sq, F0)

    print("[PASS] Theorem 1: exact DD Lambda_2^diag (13 functionals -> 6 facets, 8 verts, 1 orbit, dim F_2=2) & "
          "Lambda_3^diag (89 functionals -> 28 facets, 176 verts, 8 orbits, exact odd primes {3,7,11} in 104/176 verts); "
          "full Lambda_3 face dim = 39 (rank 24/63); t=3,4 exact gamma_3=5*sqrt2/7, gamma_4=17*sqrt2/24")


# ---------------------------------------------------------------------------
# Theorems 2 & 3: Dynamic Reserve Rigidity, Cross-Term Slice & Sharp Thresholds
# ---------------------------------------------------------------------------

def check_theorems_2_and_3(bases3, bases4):
    # 1. Exact dynamic reserve rigidity for n=1, m=3 across T-counts k=0,1,2,3,5 (36,720 states)
    cases = [
        ("phi=|0>", 0, []),
        ("phi=T|+>", 1, ["H", "T"]),
        ("phi=THT|+>", 2, ["H", "T", "H", "T"]),
        ("phi=THTHT|+>", 3, ["H", "T", "H", "T", "H", "T"]),
        ("phi=(TH)^4 T|+>", 5, ["H", "T"] * 5),
    ]
    case_data = []
    for label, k, gates in cases:
        exps = pauli_exp_1q(prepare_1q(gates))
        case_data.append({"label": label, "k": k, "exps": exps, "binding": 0, "rows": set()})

    # Also collect the exact slice constraints for phi=|0>, alpha=1, beta=0, e'=0
    slice_rows = set()
    n_states = 0
    for _, rows in dephased_rows(1, 3, bases4):
        n_states += 1
        # rows[d][neg] for d in 0..3 (I, X, Y, Z), neg in 0..7
        r_i, r_x, r_y, r_z = rows
        # Slice for phi=|0>: (I+Z)/2, X, Y at neg=0
        c0 = (r_i[0][0] + r_z[0][0], r_i[0][1] + r_z[0][1])
        slice_rows.add((c0, r_x[0], r_y[0]))

        flat = None
        for item in case_data:
            # Compute Tr(sigma * (|phi><phi| (x) rho_+^3)) proportional to sum_d <P_d>_phi * rows[d][0]
            acc = Q0
            for d in range(4):
                e = item["exps"][d]
                if e != Q0:
                    rd = (Fraction(rows[d][0][0]), Fraction(rows[d][0][1]))
                    acc = q_add(acc, q_mul(e, rd))
            if acc == Q0:
                item["binding"] += 1
                if flat is None:
                    flat = tuple(rows[d][neg] for neg in range(8) for d in range(4))
                item["rows"].add(flat)

    assert n_states == 36720
    ranks_m3 = {}
    dims_m3 = {}
    for item in case_data:
        rk = rank_q_sqrt2(item["rows"])
        ranks_m3[item["k"]] = rk
        dims_m3[item["k"]] = 32 - rk
    assert ranks_m3 == {0: 26, 1: 26, 2: 26, 3: 25, 5: 24}
    assert dims_m3 == {0: 6, 1: 6, 2: 6, 3: 7, 5: 8}
    assert case_data[0]["binding"] == 2268 and case_data[1]["binding"] == 1076
    # Upgrade "dim == 6" to "kernel == exact Theorem 2 rigid family" for k in {0, 1, 2}:
    # The 6 unconditionally linearly independent basis operators spanning {Y_+ x rho_+^3 + Y_- x rho_-^3 :
    # Y_+|_{phi^perp}=0, Y_-|_{(phi^sigma)^perp}=0} have Pauli coords (v_d, e_d) at neg=0 and (sigma(v_d), e_d) at neg=7.
    for item in case_data[:3]:
        exps = item["exps"]  # (1, v_x, v_y, v_z) in Q(sqrt2)
        basis6 = []
        for idx_p in (1, 2, 3):
            vec_p = [Q0] * 32
            vec_p[0] = exps[idx_p]
            vec_p[idx_p] = Q1
            basis6.append(tuple(vec_p))
            vec_m = [Q0] * 32
            vx_sig = (exps[idx_p][0], -exps[idx_p][1])  # Galois conjugate sigma(a + b*sqrt2) = a - b*sqrt2
            vec_m[28 + 0] = vx_sig
            vec_m[28 + idx_p] = Q1
            basis6.append(tuple(vec_m))
        assert rank_q_sqrt2(basis6) == 6
        for row in item["rows"]:
            qrow = tuple((Fraction(x[0]), Fraction(x[1])) for x in row)
            for bvec in basis6:
                assert q_dot(qrow, bvec) == Q0

    # 2. Check m=2 reserve threshold fails already at k=0 (dim 7) and k=1 (dim 8) over all 1,080 states
    ranks_m2 = {}
    dims_m2 = {}
    for label, k, gates in cases[:2]:
        exps = pauli_exp_1q(prepare_1q(gates))
        bind_rows = set()
        for _, rows in dephased_rows(1, 2, bases3):
            acc = Q0
            for d in range(4):
                e = exps[d]
                if e != Q0:
                    rd = (Fraction(rows[d][0][0]), Fraction(rows[d][0][1]))
                    acc = q_add(acc, q_mul(e, rd))
            if acc == Q0:
                bind_rows.add(tuple(rows[d][neg] for neg in range(4) for d in range(4)))
        rk2 = rank_q_sqrt2(bind_rows)
        ranks_m2[k] = rk2
        dims_m2[k] = 16 - rk2
    assert ranks_m2 == {0: 9, 1: 8}
    assert dims_m2 == {0: 7, 1: 8}

    # 3. Exact cross-term slice at n=1, phi=|0>, m=3: exact square |Re e|, |Im e| <= (5*sqrt2 - 7)/2
    two_h = (Fraction(-7), Fraction(5))  # (1 + sqrt2)^{-3} = 5*sqrt2 - 7
    assert q_mul(two_h, (Fraction(7), Fraction(5))) == Q1
    tight = set()
    for c0, c1, c2 in slice_rows:
        q0 = (Fraction(c0[0]), Fraction(c0[1]))
        q1 = (Fraction(c1[0]), Fraction(c1[1]))
        q2 = (Fraction(c2[0]), Fraction(c2[1]))
        for sx in (1, -1):
            for sy in (1, -1):
                val = q_add(q0, q_add(q_mul((sx * two_h[0], sx * two_h[1]), q1),
                                      q_mul((sy * two_h[0], sy * two_h[1]), q2)))
                assert q_sign(val) >= 0
        if q2 == Q0 and q1 != Q0:
            s1 = q_sign(q1)
            if q_add(q0, q_mul((-s1 * two_h[0], -s1 * two_h[1]), q1)) == Q0:
                tight.add(("x", s1))
        if q1 == Q0 and q2 != Q0:
            s2 = q_sign(q2)
            if q_add(q0, q_mul((-s2 * two_h[0], -s2 * two_h[1]), q2)) == Q0:
                tight.add(("y", s2))
    assert tight == {("x", 1), ("x", -1), ("y", 1), ("y", -1)}

    # 4. Cross-term quadratic-form test-state identity (floating point, 400 random cases, j=1,2)
    rng = random.Random(7)
    sq2 = math.sqrt(2.0)
    w8 = cmath.exp(1j * math.pi / 4.0)
    ket_t = [1.0 / sq2, w8 / sq2]
    ket_tp = [1.0 / sq2, -w8 / sq2]
    plus = [1.0 / sq2, 1.0 / sq2]
    minus = [1.0 / sq2, -1.0 / sq2]

    def inner(u, v):
        return sum(a.conjugate() * b for a, b in zip(u, v))

    def apply1(M, v):
        return [M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1]]

    had = [[1.0 / sq2, 1.0 / sq2], [1.0 / sq2, -1.0 / sq2]]
    tdg = [[1.0, 0.0], [0.0, w8.conjugate()]]
    ztdg = [[1.0, 0.0], [0.0, -w8.conjugate()]]
    phi, ux = (apply1(tdg, apply1(had, v)) for v in ([1.0, 0.0], [0.0, 1.0]))
    phip, uxp = (apply1(ztdg, apply1(had, v)) for v in ([1.0, 0.0], [0.0, 1.0]))
    b_prob = (1.0 + 1.0 / sq2) / 2.0
    gp, gm = inner(ket_t, plus), inner(ket_t, minus)
    hp, hm = inner(ket_tp, plus), inner(ket_tp, minus)
    z_ratio = gp / gm
    assert abs(z_ratio + 1j * (1.0 + sq2)) < 1e-12
    assert abs(hp / hm - 1.0 / z_ratio) < 1e-12

    def quad_val(v, base, ortho, diag, cross):
        vb, vo = inner(base, v), inner(ortho, v)
        return (diag * abs(vb) ** 2 + 2.0 * (cross * vb.conjugate() * vo).real).real

    # 4a. Direct 4-qubit state-vector verification of stabilizer test states |tau_dir(q)>, |tau_mir(q)>
    # for U = T^dag H (n=1, k=1, j=1, m=3): qubits (0:data, 1:gadget anc, 2:ratio, 3:suppressor).
    def apply_4q_h(st, q):
        out = list(st)
        b = 1 << q
        for x in range(16):
            if not (x & b):
                u, w = st[x], st[x | b]
                out[x] = (u + w) / sq2
                out[x | b] = (u - w) / sq2
        return out

    def apply_4q_cx(st, c, t):
        out = list(st)
        cb, tb = 1 << c, 1 << t
        for x in range(16):
            if x & cb:
                out[x] = st[x ^ tb]
        return out

    def apply_4q_phase(st, q, ph):
        b = 1 << q
        return [a * ph if (x & b) else a for x, a in enumerate(st)]

    def apply_4q_x(st, q):
        b = 1 << q
        return [st[x ^ b] for x in range(16)]

    worst = 0.0
    for mirror in (False, True):
        for c in range(4):
            st = [0j] * 16
            st[0] = 1.0 + 0j
            st = apply_4q_h(st, 0)
            st = apply_4q_phase(st, 0, 1j ** c)
            st = apply_4q_cx(st, 0, 2)
            if not mirror:
                st = apply_4q_x(st, 2)
            st = apply_4q_h(st, 2)
            if mirror:
                st = apply_4q_x(st, 3)
            st = apply_4q_h(st, 3)
            # Apply G_U = CNOT(0 -> 1) * H_0 on data q0 and gadget ancilla q1
            st = apply_4q_h(st, 0)
            st = apply_4q_cx(st, 0, 1)
            proj_p = [0j, 0j]
            proj_m = [0j, 0j]
            for x in range(16):
                q0 = x & 1
                r1, r2, r3 = (x >> 1) & 1, (x >> 2) & 1, (x >> 3) & 1
                proj_p[q0] += (ket_t[r1] * ket_t[r2] * ket_t[r3]).conjugate() * st[x]
                proj_m[q0] += (ket_tp[r1] * ket_tp[r2] * ket_tp[r3]).conjugate() * st[x]
            ic = 1j ** c
            ap = (gp, gm, gm) if mirror else (gm, gp, gp)
            am = (hp, hm, hm) if mirror else (hm, hp, hp)
            vp_exp = [(ap[0] * phi[q] + ic * ap[1] * ux[q]) * ap[2] / 2.0 for q in range(2)]
            vm_exp = [(am[0] * phip[q] + ic * am[1] * uxp[q]) * am[2] / 2.0 for q in range(2)]
            err_p = max(abs(a - b) for a, b in zip(proj_p, vp_exp))
            err_m = max(abs(a - b) for a, b in zip(proj_m, vm_exp))
            assert err_p < 1e-12 and err_m < 1e-12
            worst = max(worst, err_p, err_m)

    # 4a'. Direct 8-qubit state-vector verification of the general Clifford construction
    # in Theorem 3(1) for n=2, x=(1,1), k=1, j=2, s=1 (m=6 reserve qubits; 256 amplitudes),
    # U = (T^dag H)_0 (x) H_1: qubits (0,1:data, 2:gadget, 3,4:ratio, 5,6:suppressor, 7:spare).
    def apply_nq_h(st, q):
        out = list(st)
        b = 1 << q
        for idx in range(len(st)):
            if not (idx & b):
                u, w = st[idx], st[idx | b]
                out[idx] = (u + w) / sq2
                out[idx | b] = (u - w) / sq2
        return out

    def apply_nq_cx(st, c, t):
        out = list(st)
        cb, tb = 1 << c, 1 << t
        for idx in range(len(st)):
            if idx & cb:
                out[idx] = st[idx ^ tb]
        return out

    def apply_nq_cz(st, a, b):
        mask = (1 << a) | (1 << b)
        return [-val if (idx & mask) == mask else val for idx, val in enumerate(st)]

    def apply_nq_phase(st, q, ph):
        b = 1 << q
        return [val * ph if (idx & b) else val for idx, val in enumerate(st)]

    def apply_nq_x(st, q):
        b = 1 << q
        return [st[idx ^ b] for idx in range(len(st))]

    # Exact 2-qubit U|00>, U|11>, U^sigma|00>, U^sigma|11> for U = (T^dag H)_0 (x) H_1
    def kron2(v0, v1):
        return [v0[idx & 1] * v1[(idx >> 1) & 1] for idx in range(4)]

    phi2 = kron2(phi, plus)
    ux2 = kron2(ux, minus)
    phi2p = kron2(phip, plus)
    ux2p = kron2(uxp, minus)
    # C = 2^{-(k+s+1)/2} = 2^{-3/2} (combines 1/sqrt2 from state norm, 2^{-k/2} from G_U, and <T|0>^s = 2^{-s/2})
    c_pref = 2.0 ** (-1.5)
    for mirror in (False, True):
        for q_ph in range(4):
            st8 = [0j] * 256
            st8[0] = 1.0 + 0j
            # Prepare (S^q H |0>)_0 |0>_1 |0>_2 |-+^2>_{3,4} |+-^2>_{5,6} |0>_7
            st8 = apply_nq_h(st8, 0)
            st8 = apply_nq_phase(st8, 0, 1j ** q_ph)
            for rq in (3, 4):
                if not mirror:
                    st8 = apply_nq_x(st8, rq)
                st8 = apply_nq_h(st8, rq)
            for sq in (5, 6):
                if mirror:
                    st8 = apply_nq_x(st8, sq)
                st8 = apply_nq_h(st8, sq)
            # Apply prod_l CZ(0, r_l) and CNOT(0 -> 1)
            st8 = apply_nq_cz(st8, 0, 3)
            st8 = apply_nq_cz(st8, 0, 4)
            st8 = apply_nq_cx(st8, 0, 1)
            # Apply G_U = CNOT(0 -> 2) * H_0 * H_1
            st8 = apply_nq_h(st8, 0)
            st8 = apply_nq_h(st8, 1)
            st8 = apply_nq_cx(st8, 0, 2)
            p8_p = [0j] * 4
            p8_m = [0j] * 4
            for idx in range(256):
                d_bits = idx & 3
                wt_p = 1.0 + 0j
                wt_m = 1.0 + 0j
                for rq in range(2, 8):
                    bit = (idx >> rq) & 1
                    wt_p *= ket_t[bit].conjugate()
                    wt_m *= ket_tp[bit].conjugate()
                p8_p[d_bits] += wt_p * st8[idx]
                p8_m[d_bits] += wt_m * st8[idx]
            iq = 1j ** q_ph
            if mirror:
                v8p = [c_pref * ((gp ** 2) * (gm ** 2) * phi2[d] + iq * (gm ** 4) * ux2[d]) for d in range(4)]
                v8m = [c_pref * ((hp ** 2) * (hm ** 2) * phi2p[d] + iq * (hm ** 4) * ux2p[d]) for d in range(4)]
            else:
                v8p = [c_pref * ((gm ** 2) * (gp ** 2) * phi2[d] + iq * (gp ** 4) * ux2[d]) for d in range(4)]
                v8m = [c_pref * ((hm ** 2) * (hp ** 2) * phi2p[d] + iq * (hp ** 4) * ux2p[d]) for d in range(4)]
            ep8 = max(abs(a - b) for a, b in zip(p8_p, v8p))
            em8 = max(abs(a - b) for a, b in zip(p8_m, v8m))
            assert ep8 < 1e-12 and em8 < 1e-12
            worst = max(worst, ep8, em8)

    # 4b. Cross-term quadratic-form test-state identity (floating point, 400 random cases, j=1,2)
    for j in (1, 2):
        for mirror in (False, True):
            for trial in range(100):
                alpha = rng.uniform(-0.1, 1.1)
                beta = 1.0 - alpha
                e = complex(rng.uniform(-1.0, 1.0), rng.uniform(-1.0, 1.0))
                ep = complex(rng.uniform(-1.0, 1.0), rng.uniform(-1.0, 1.0))
                c = trial % 4
                ic = 1j ** c
                if mirror:
                    ap, am = (gp ** j, gm ** j, gm ** j), (hp ** j, hm ** j, hm ** j)
                    pred = 1.0 + 2.0 * (ic * (z_ratio ** (-j) * e + z_ratio ** j * ep)).real
                else:
                    ap, am = (gm ** j, gp ** j, gp ** j), (hm ** j, hp ** j, hp ** j)
                    pred = 1.0 + 2.0 * (ic * (z_ratio ** j * e + z_ratio ** (-j) * ep)).real
                # Unnormalized projections of test state onto (rho_+^m) and (rho_-^m)
                # Gadget maps |0> -> phi/sqrt2, |1> -> ux/sqrt2 on +, and phip/sqrt2, uxp/sqrt2 on -
                v_plus = [(ap[0] * phi[q] + ic * ap[1] * ux[q]) * ap[2] / 2.0 for q in range(2)]
                v_minus = [(am[0] * phip[q] + ic * am[1] * uxp[q]) * am[2] / 2.0 for q in range(2)]
                direct = quad_val(v_plus, phi, ux, alpha, e) + quad_val(v_minus, phip, uxp, beta, ep)
                scale_fac = ((b_prob * (1.0 - b_prob)) ** j) / 4.0
                worst = max(worst, abs(direct - scale_fac * pred))
    assert worst < 1e-12

    # Exact Q(zeta_8) verification of T-gadget Kraus dephasing cancellation:
    # sum_{b in {0,1}} D_b(T)^dag O D_b(T^perp) == 0 for every 1-qubit Pauli O in {I, X, Y, Z}.
    Z0, Z1, Z_ZETA, Z_I = (F0, F0, F0, F0), (F1, F0, F0, F0), (F0, F1, F0, F0), (F0, F0, F1, F0)
    Z_MZETA = (F0, -F1, F0, F0)
    Z_MI = (F0, F0, -F1, F0)
    Z_M1 = (-F1, F0, F0, F0)
    # Unnormalized by 1/sqrt(2): D0(T)=T, D1(T)=zeta*T, D0(T^perp)=ZT, D1(T^perp)=-zeta*ZT
    mat_t = ((Z1, Z0), (Z0, Z_ZETA))
    mat_zt = ((Z1, Z0), (Z0, Z_MZETA))
    def mat_scale(s, m):
        return tuple(tuple(z_mul(s, x) for x in row) for row in m)
    def mat_dag(m):
        return tuple(tuple(z_conj(m[c][r]) for c in range(2)) for r in range(2))
    def mat_mul(a, b):
        return tuple(tuple(z_add(z_mul(a[r][0], b[0][c]), z_mul(a[r][1], b[1][c])) for c in range(2)) for r in range(2))
    d_t = [mat_t, mat_scale(Z_ZETA, mat_t)]
    d_tp = [mat_zt, mat_scale(Z_MZETA, mat_zt)]
    paulis_1q = [
        ((Z1, Z0), (Z0, Z1)),
        ((Z0, Z1), (Z1, Z0)),
        ((Z0, Z_MI), (Z_I, Z0)),
        ((Z1, Z0), (Z0, Z_M1)),
    ]
    for op in paulis_1q:
        t0 = mat_mul(mat_mul(mat_dag(d_t[0]), op), d_tp[0])
        t1 = mat_mul(mat_mul(mat_dag(d_t[1]), op), d_tp[1])
        for r in range(2):
            for c in range(2):
                assert z_add(t0[r][c], t1[r][c]) == Z0

    print("[PASS] Theorems 2, 3 & 4: n=1, m=3 exact solution dims by T-count = "
          f"{dims_m3} (ranks {ranks_m3}; rigid=6 for k<=2, breaks to 7 at k=3, 8 at k=5); "
          f"m=2 fails already at k=0,1 ({dims_m2}, ranks {ranks_m2}); exact cross-term feasible square "
          "|(Re e, Im e)|_inf <= (5*sqrt2-7)/2 = 0.035534; explicit 4q & 8q Clifford test-state projections & "
          f"400 random cross-term identities match to {worst:.2e}")


def main():
    bases2 = lagrangian_bases(2)
    bases3 = lagrangian_bases(3)
    bases4 = lagrangian_bases(4)
    assert (len(bases2), len(bases3), len(bases4)) == (15, 135, 2295)
    check_theorem_1(bases2, bases3, bases4)
    check_theorems_2_and_3(bases3, bases4)
    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
