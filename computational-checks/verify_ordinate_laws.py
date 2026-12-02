#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Reproduce the December supplement using the November finite-field arithmetic.

The quadratic, mixed-character-sum and cubic L-polynomial identities are checked
with integers. Only the reported empirical CDF distances use floating point.
Run from any directory with Python >=3.10 and NumPy, with assertions enabled.
"""
import argparse
from collections import Counter
from itertools import product
import json
from math import acos, pi, sqrt
from pathlib import Path

import numpy as np

from verify_twist_torsion import Curve, Field

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research/2026-12-01-ordinate-laws/finite_checks.json"


def semicircle_cdf(x):
    x = max(-2.0, min(2.0, float(x)))
    return 1 - acos(x / 2) / pi + x * sqrt(max(0, 4-x*x)) / (4*pi)


def quadratic(E):
    F, n, d = E.F, E.N-E.d, E.d
    q = F.q
    # All matrix entries are integral. This bound covers the row sums, matrix
    # products and final dot products below, including f*f*f squared.
    assert 8 * E.N**5 < 2**63
    L = E.convolution_matrix()
    corr = F.epsilon * (L @ E.f)
    A = E.auxiliary_traces()
    # At O the good fibre is the (-1)-twist of E. At a puncture use the
    # Frobenius trace on the inertia-invariant line of the multiplicative fibre.
    def completed(P):
        if P is None:
            return F.epsilon * E.t
        x, y = P
        return F.chi[E.derivative(x)] if y == 0 else A[x]

    residual = corr.copy()
    for i, T in enumerate(E.points):
        projected = sum(E.kappa[S] * completed(E.add(T, S)) for S in E.D)
        assert int(corr[i]) == q * E.kappa.get(T, 0) - F.epsilon * projected
        residual[i] -= n * E.kappa.get(T, 0)
    # A direct sum over labelled triangles, independent of the f*f*f norm.
    triangle = sum(int(residual[i])*int(residual[j]) *
                   int(residual[E.index[E.negative(E.add(P, Q))]])
                   for i, P in enumerate(E.points) for j, Q in enumerate(E.points))
    triple = L @ (L @ E.f)
    m6 = int(triple @ triple)
    m4 = int(corr @ corr)
    assert m6 == 3*n*d*m4 - 2*d*d*n**3 + triangle
    seen, reps = set(), []
    for P in E.points:
        if P not in seen:
            reps.append(E.index[P])
            seen.update(E.add(P, S) for S in E.D)
    K = L[np.ix_(reps, reps)]
    gamma = 1 if F.epsilon == 1 else -1j
    xs = np.linalg.eigvalsh(gamma * sqrt(d/q) * K)
    assert np.max(np.abs(xs)) <= 2 + 1e-10
    cdf = np.array([semicircle_cdf(x) for x in xs])
    ranks = np.arange(len(xs)) / len(xs)
    distance = float(max(np.max(cdf-ranks), np.max(ranks+1/len(xs)-cdf)))
    assert distance <= 5*(d/q)**0.125 + 1e-10
    return dict(q=q, a=E.a, b=E.b, d=d, N=E.N, m4=m4, m6=m6, triangle=triangle,
                cdf_distance=round(distance, 9))


# Exact Eisenstein integers a+b*w, w^2+w+1=0. The cubic character is zero
# at zero. Conjugation sends w to -1-w.
ZERO, ONE, W, W2 = (0, 0), (1, 0), (0, 1), (-1, -1)


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def times(k, x):
    return k*x[0], k*x[1]


def mul(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c-b*d


def conj(x):
    return x[0]-x[1], -x[1]


def abs2(x):
    return mul(x, conj(x))[0]


def cubic_char(F):
    exponent = (F.q-1)//3
    image = [F.power(x, exponent) for x in range(1, F.q)]
    w = min(set(image)-{1})
    lookup = {1: ONE, w: W, F.mul[w][w]: W2}
    return [ZERO]+[lookup[x] for x in image]


def cubic_factor(E, char):
    value = ONE
    for gx in E.g:
        value = add(value, char[gx])
    assert abs2(value) == E.F.q
    return value


def group_product(E, f, h):
    out = [ZERO]*E.N
    for i, P in enumerate(E.points):
        for j, Q in enumerate(E.points):
            k = E.index[E.add(P, Q)]
            out[k] = add(out[k], mul(f[i], h[j]))
    return out


def norm_pushforward(E, ext, power, char):
    """Trace weights at Norm(P), using the elliptic sum of Frobenius conjugates."""
    p, F = E.F.p, ext.F
    result = [ZERO]*E.N
    for P in ext.points:
        Q, norm_point = P, None
        for _ in range(power):
            norm_point = ext.add(norm_point, Q)
            if Q is not None:
                Q = (F.power(Q[0], p), F.power(Q[1], p))
        assert Q == P and norm_point in E.index
        unit = ONE if P is None else char[F.power(P[1], (F.q-1)//(p-1))]
        idx = E.index[norm_point]
        result[idx] = add(result[idx], unit)
    return result


def cubic_newton(fields):
    # This entire test is performed in Z[w][E(F_7)]. It checks all complex
    # group characters at once, including characters of order divisible by 3.
    base = fields[0]
    char = cubic_char(base)
    rows = []
    for a, b in product(range(7), repeat=2):
        if not base.nonsingular(a, b):
            continue
        E = Curve(base, a, b)
        f1 = [ONE if P is None else char[P[1]] for P in E.points]
        f2, f3 = [norm_pushforward(E, Curve(F, a, b), j, char)
                  for j, F in enumerate(fields[1:], 2)]
        f11 = group_product(E, f1, f1)
        f111, f12 = group_product(E, f11, f1), group_product(E, f1, f2)
        D = cubic_factor(E, char)
        for i, P in enumerate(E.points):
            inv = E.index[E.negative(P)]
            assert add(f11[i], f2[i]) == times(2, mul(D, conj(f1[inv])))
            numerator = add(add(f111[i], times(3, f12[i])), times(2, f3[i]))
            assert numerator == (times(6*7, D) if P is None else ZERO)
        rows.append(dict(a=a, b=b, N=E.N, D=D))
    return rows


def joint(E, beta):
    F, q = E.F, E.F.q
    def phi(P):
        if P is None:
            return None
        return F.mul[beta][P[0]], P[1]

    def psi(P):
        return E.add(E.multiply(2, P), phi(P))

    traces = E.auxiliary_traces()
    A = lambda P: F.epsilon*E.t if P is None else traces[P[0]]
    rows = []
    for T in E.points:
        chain = [T, psi(T), psi(psi(T))]
        if any(P is not None and P[1] == 0 for P in chain):
            continue
        rows.append([A(P) for P in chain])
    pairs = []
    for T in E.points:
        P = psi(T)
        if P in E.D[1:] or T in E.D[1:]:
            continue
        pairs.append((A(T), A(P)))
    # Symmetric-power traces Q_j(a) = q^(j/2)*U_j(a/(2*sqrt(q))).
    def sym(j, a):
        last, current = 1, a
        if j == 0:
            return last
        for _ in range(2, j+1):
            last, current = current, a*current-q*last
        return current

    sums = {}
    for j, k in ((1, 0), (0, 1), (1, 1), (1, 2), (2, 2), (3, 1)):
        s = sum(sym(j, x)*sym(k, y) for x, y in pairs)
        assert s*s <= (9*(j+1)*(k+1))**2 * q**(1+j+k)
        sums[f"{j},{k}"] = s
    three = sum(x*y*z for x, y, z in rows)
    assert three**2 <= (27*8)**2 * q**4
    return dict(q=q, b=E.b, beta=beta, pairs=len(pairs), triples=len(rows),
                pair_sums=sums, triple_sum=three)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUT)
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    quadratics, samples, joint_rows, cubic_norms = Counter(), [], [], Counter()
    fields = {}
    specs = [(p, [0, 1]) for p in (5, 7, 11, 13, 17, 19, 31, 43, 61, 97)]
    specs += [(5, [2, 0, 1]), (7, [1, 0, 1])]
    for p, modulus in specs:
        F = Field(p, modulus)
        fields[F.q] = F
        q = F.q
        sample = product(range(q), repeat=2) if q <= 13 else [
            (0, 1), (1, 0), (1, 1), (2, 1), (3, 0), (2, q-1), (q-2, 3)]
        if q % 3 == 1:
            char = cubic_char(F)
            beta = min(x for x in range(2, q) if F.power(x, 3) == 1)
            for b in range(1, min(7, q)):
                joint_rows.append(joint(Curve(F, 0, b), beta))
        for a, b in sample:
            if F.nonsingular(a, b):
                E = Curve(F, a, b)
                row = quadratic(E)
                quadratics[q] += 1
                samples.append(row)
                if q % 3 == 1:
                    cubic_factor(E, char)
                    cubic_norms[q] += 1
    cubic = cubic_newton([fields[7], fields[49], Field(7, [5, 0, 0, 1])])
    report = dict(all_passed=True, quadratic_models=sum(quadratics.values()),
                  quadratic_by_q=dict(quadratics), cubic_norm_by_q=dict(cubic_norms),
                  cubic_newton_models=len(cubic), cubic_newton_characters=sum(r["N"] for r in cubic),
                  cubic_newton_base=7, cubic_extension_moduli=[[1,0,1],[5,0,0,1]],
                  joint_models=len(joint_rows), quadratic=samples, cubic_newton=cubic,
                  joint=joint_rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
    print(f"PASS: {len(samples)} quadratic models, {len(joint_rows)} joint models, "
          f"{len(cubic)} cubic Newton models / {report['cubic_newton_characters']} characters.")


if __name__ == "__main__":
    main()
