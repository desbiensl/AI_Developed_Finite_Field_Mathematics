#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Exact higher Fourier moments on finite elliptic groups.

Place next to verify_twist_torsion.py, or pass --arithmetic-checker explicitly.
That module supplies the finite-field arithmetic and elliptic group law. This
program independently chooses invariant-factor group coordinates and computes
moments by INTEGER cyclic convolution, without FFTs or numerical eigenvalues.

For G=C_n1 x C_n2, a maximum-order point generates C_n2. A point of order n1
whose image generates the quotient supplies a complement. We explicitly check
that the resulting grid enumerates every rational point exactly once.

Let C(T)=sum_P f(P)f(P+T). Integer arrays give C, C*C, and C*C*C. Python
arbitrary-precision final dot products give even moments through degree 12.
The same arrays give signed odd moments through degree 7. Every NumPy integer
convolution has a proved intermediate bound checked BEFORE it is evaluated.

The default sample contains every j-value other than 0 and 1728 in tested fields
of size at most 127, a deterministic sample of 48 distinct such j-values in the
larger tested prime fields, and all quadratic-twist pairs of classes at j=0 and
j=1728. It also includes five specified curves and their twists over F625.
These are finite checks, not a proof of a limiting distribution.
"""
from __future__ import annotations

import argparse
from collections import Counter
import csv
import hashlib
import importlib.util
import json
from pathlib import Path
import platform
import random
import time

import numpy as np


DEGREES = (1, 2, 3, 4, 5, 6, 7, 8, 10, 12)
CATALAN = {1: 0, 2: 1, 3: 0, 4: 2, 5: 0, 6: 5, 7: 0,
           8: 14, 10: 42, 12: 132}
PRIMES = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43,
          59, 83, 101, 127, 163, 197, 239, 293, 389, 499, 509, 1009)
INT64_LIMIT = int(np.iinfo(np.int64).max)


def prime_factors(n):
    answer, p = [], 2
    while p*p <= n:
        if n % p == 0:
            answer.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        answer.append(n)
    return answer


def invariant_coordinates(E):
    factors = prime_factors(E.N)

    def order(P):
        n = E.N
        for p in factors:
            while n % p == 0 and E.multiply(n//p, P) is None:
                n //= p
        return n

    n2, index = max((order(P), i) for i, P in enumerate(E.points))
    P, n1 = E.points[index], E.N//n2
    assert n1*n2 == E.N and n2 % n1 == 0 and (E.F.q-1) % n1 == 0
    multiples = [None]
    for _ in range(1, n2):
        multiples.append(E.add(multiples[-1], P))
    subgroup = set(multiples)
    assert len(subgroup) == n2 and E.add(multiples[-1], P) is None
    quotient_primes = prime_factors(n1)
    Q = next(Q for Q in E.points if E.multiply(n1, Q) is None
             and all(E.multiply(n1//p, Q) not in subgroup for p in quotient_primes))
    grid, A = [], None
    for _ in range(n1):
        grid.append([E.add(A, B) for B in multiples])
        A = E.add(A, Q)
    assert A is None
    enumerated = [P for row in grid for P in row]
    assert len(set(enumerated)) == E.N and set(enumerated) == set(E.points)
    f = np.array([[0 if P is None else E.F.chi[P[1]] for P in row]
                  for row in grid], dtype=np.int64)
    assert all(f[-a % n1, -b % n2] == E.F.epsilon*f[a, b]
               for a in range(n1) for b in range(n2))
    return f, n1, n2


def integer_convolution(x, y, counters):
    """Exact convolution on C_n1 x C_n2, guarded against int64 overflow."""
    n1, n2 = x.shape
    assert y.shape == x.shape and x.dtype == y.dtype == np.dtype('int64')
    bound = n1*n2*max(abs(int(v)) for v in x.flat)*max(abs(int(v)) for v in y.flat)
    # Every partial sum has at most n1*n2 products, so this also guards the
    # linear np.convolve calls and both stages of cyclic folding.
    if bound >= INT64_LIMIT:
        raise OverflowError(f'Unsafe int64 convolution bound: {bound}')
    counters['integer_convolutions'] += 1
    counters['largest_intermediate_bound'] = max(counters['largest_intermediate_bound'], bound)
    z = np.zeros_like(x)
    for i in range(n1):
        for j in range(n1):
            w = np.convolve(x[i], y[j])
            z[(i+j) % n1] += w[:n2]
            if n2 > 1:
                z[(i+j) % n1, :n2-1] += w[n2:]
    return z


def integer_dot(x, y):
    """Final sums deliberately use Python arbitrary-precision integers."""
    return sum(int(a)*int(b) for a, b in zip(x.flat, y.flat))


def matrix_checks(E, moments, residuals, counters):
    """Independent dense-matrix verification, only on the small-field subset."""
    assert E.N**7 < INT64_LIMIT
    L = E.convolution_matrix()
    C = E.F.epsilon*(L @ E.f)
    assert moments[4] == integer_dot(C, C)
    reps, seen = [], set()
    for P in E.points:
        if P not in seen:
            reps.append(P)
            seen.update(E.add(P, S) for S in E.D)
    indices = [E.index[P] for P in reps]
    K = L[np.ix_(indices, indices)]
    assert K.shape == (E.m, E.m) and np.array_equal(K.T, E.F.epsilon*K)
    H = K @ K.T
    H2 = H @ H
    H3 = H2 @ H
    assert moments[6] == E.d**5*integer_dot(H2[0], H[:, 0])
    assert moments[8] == E.d**7*integer_dot(H2[0], H2[:, 0])
    R = H-(E.m-1)*np.eye(E.m, dtype=np.int64)
    R2 = R @ R
    assert residuals['R2'] == int(R2[0, 0])
    assert residuals['R3'] == integer_dot(R2[0], R[:, 0])
    assert residuals['R4'] == integer_dot(R2[0], R2[:, 0])
    assert E.m*residuals['R3'] == integer_dot(R2, R)
    assert E.m*residuals['R4'] == integer_dot(R2, R2)
    if E.F.epsilon == 1:
        assert moments[3] == E.d**2*integer_dot(H[0], K[:, 0])
        assert moments[5] == E.d**4*integer_dot(H2[0], K[:, 0])
        assert moments[7] == E.d**6*integer_dot(H3[0], K[:, 0])
    counters['matrix_checks'] += 1


def normalized(moments, d, size):
    if size == 0:
        return None
    return {str(k): moments[k]/(d**(k/2-1)*size**(k/2)) for k in DEGREES}


def curve_check(E, counters, matrix_max_q):
    f, n1, n2 = invariant_coordinates(E)
    C = E.F.epsilon*integer_convolution(f, f, counters)
    C2 = integer_convolution(C, C, counters)
    C3 = integer_convolution(C, C2, counters)
    n, d, m, q = E.N-E.d, E.d, E.m, E.F.q
    assert int(C[0, 0]) == n
    moments = {1: 0, 2: n, 3: integer_dot(f, C), 4: integer_dot(C, C),
               5: integer_dot(f, C2), 6: integer_dot(C, C2),
               7: integer_dot(f, C3), 8: integer_dot(C2, C2),
               10: integer_dot(C2, C3), 12: integer_dot(C3, C3)}
    if E.F.epsilon == -1:
        assert all(moments[k] == 0 for k in (1, 3, 5, 7))
        counters['odd_symmetry_models'] += 1
    assert all(value % d**(k-1) == 0 for k, value in moments.items())
    assert all(moments[k]**2 <= moments[k-2]*moments[k+2] for k in (4, 6, 8, 10))
    assert all((moments[k]//d**(k-1)) % 2 == (m-1) % 2 for k in (2, 4, 6, 8, 10, 12))
    for S in E.D:
        assert all(E.f[E.index[E.add(P, S)]] == E.kappa[S]*E.f[E.index[P]] for P in E.points)
    for S in E.D:
        for T in E.D:
            assert E.kappa[E.add(S, T)] == E.kappa[S]*E.kappa[T]
    v = m-1
    r2 = moments[4]//d**3-v*v
    r3 = moments[6]//d**5-v**3-3*v*r2
    r4 = moments[8]//d**7-v**4-6*v*v*r2-4*v*r3
    assert r3 % 2 == 0 and r4 >= r2*r2
    if m % 2:
        assert (r3-(m-1)*(m-2)) % 4 == 0
    else:
        assert r3 % 16 == 0
        assert all((moments[k]//d**(k-1)-(m-1)**(k//2)) % 4 == 0
                   for k in (2, 4, 6, 8, 10, 12))
        if E.F.epsilon == -1:
            assert all((moments[k]//d**(k-1)-(m-1)**(k//2)) % 8 == 0
                       for k in (2, 4, 6, 8, 10, 12))
    residuals = dict(R2=r2, R3=r3, R4=r4)
    if q <= matrix_max_q:
        matrix_checks(E, moments, residuals, counters)
    s = q+1-d
    q_scale = normalized(moments, d, q)
    s_scale = normalized(moments, d, s)
    unit = normalized(moments, d, n)
    assert abs(q_scale['2']-n/q) < 1e-12
    if unit is None:
        assert all(value == 0 for value in moments.values())
        counters['zero_variance_models'] += 1
    else:
        assert abs(unit['2']-1) < 1e-12
    counters['models'] += 1
    counters['d_'+str(d)] += 1
    counters['largest_raw_moment_bits'] = max(counters['largest_raw_moment_bits'],
                                             max(abs(v).bit_length() for v in moments.values()))
    return dict(N=E.N, t=E.t, d=d, m=m, s=s, n1=n1, n2=n2,
                kappa_trivial=all(value == 1 for value in E.kappa.values()),
                raw={str(k): value for k, value in moments.items()},
                q_scale=q_scale, pair_unit_scale=s_scale, individual_unit_variance=unit,
                centered_gram=residuals)


def choose_representatives(F, limit, seed):
    """Distinct non-exceptional j-values, plus classes at j=0 and j=1728."""
    q = F.q
    ordinary = [j for j in range(q) if j not in (0, F.c(1728))]
    random.Random(seed).shuffle(ordinary)
    rows = []
    for j in ordinary[:limit]:
        z = F.mul[j][F.inv[F.sub[F.c(1728)][j]]]
        rows.append((F.mul[F.c(3)][z], F.mul[F.c(2)][z], j))
    for power, which in ((6, 0), (4, 1)):
        unseen = set(range(1, q))
        powers = {F.power(z, power) for z in range(1, q)}
        while unseen:
            c = min(unseen)
            pair = (0, c) if which == 0 else (c, 0)
            twist = F.twist(*pair)
            tc = twist[1] if which == 0 else twist[0]
            unseen.difference_update({F.mul[c][v] for v in powers} |
                                     {F.mul[tc][v] for v in powers})
            rows.append((*pair, 0 if which == 0 else F.c(1728)))
    return rows


def summarize(rows):
    stats = []
    for d in (1, 2, 4):
        for trivial in (True, False):
            selected = [r for r in rows if r['single']['d'] == d
                        and r['single']['kappa_trivial'] == trivial]
            if not selected:
                continue
            group = dict(d=d, kappa_trivial=trivial, pairs=len(selected), moments={})
            for k in DEGREES:
                vals = [r['paired_q_scale'][str(k)] for r in selected]
                singles = [r[s]['q_scale'][str(k)] for r in selected for s in ('single', 'twist_single')]
                units = [r[s]['individual_unit_variance'][str(k)] for r in selected
                         for s in ('single', 'twist_single') if r[s]['individual_unit_variance'] is not None]
                group['moments'][str(k)] = dict(catalan_target=CATALAN[k],
                    pair_q_mean=sum(vals)/len(vals), pair_q_min=min(vals), pair_q_max=max(vals),
                    individual_q_min=min(singles), individual_q_max=max(singles),
                    individual_unit_mean=sum(units)/len(units) if units else None,
                    individual_unit_min=min(units) if units else None,
                    individual_unit_max=max(units) if units else None)
            stats.append(group)
    return stats


def write_csv(path, fields):
    names = ['q', 'p', 'epsilon', 'a', 'b', 'j', 'd', 'kappa_trivial', 'N', 't', 'n1', 'n2']
    names += [f'{scale}_m{k}' for scale in ('q', 'unit') for k in DEGREES]
    names += [f'pair_q_m{k}' for k in DEGREES]
    with path.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=names, lineterminator='\n')
        writer.writeheader()
        for field in fields:
            for pair in field['rows']:
                for key, coefficients in (('single', (pair['a'], pair['b'])), ('twist_single', pair['twist'])):
                    row = pair[key]
                    flat = dict(q=field['q'], p=field['p'], epsilon=field['epsilon'],
                                a=coefficients[0], b=coefficients[1], j=pair['j'],
                                **{k: row[k] for k in ('d', 'kappa_trivial', 'N', 't', 'n1', 'n2')})
                    for k in DEGREES:
                        flat[f'q_m{k}'] = row['q_scale'][str(k)]
                        flat[f'unit_m{k}'] = (row['individual_unit_variance'][str(k)]
                                                if row['individual_unit_variance'] is not None else '')
                        flat[f'pair_q_m{k}'] = pair['paired_q_scale'][str(k)]
                    writer.writerow(flat)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--arithmetic-checker', type=Path,
                        default=Path(__file__).with_name('verify_twist_torsion.py'))
    parser.add_argument('--output', type=Path, default=Path(__file__).resolve().parents[1]/
                        'research/2026-11-29-individual-higher-moments/higher_moments_results.json')
    parser.add_argument('--max-prime', type=int, default=1009,
                        help='Upper cutoff within the explicitly documented prime list; not all primes.')
    parser.add_argument('--ordinary-j-limit', type=int, default=48)
    parser.add_argument('--matrix-check-max-q', type=int, default=43)
    parser.add_argument('--seed', type=int, default=20261129)
    parser.add_argument('--no-extensions', action='store_true')
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit('Assertions must be enabled; do not run with Python -O.')
    module_spec = importlib.util.spec_from_file_location('torsion_arithmetic', args.arithmetic_checker)
    arithmetic = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(arithmetic)
    specs = [(p, [0, 1], None) for p in PRIMES if p <= args.max_prime]
    if not args.no_extensions:
        specs += [(5, [2, 0, 1], None), (7, [1, 0, 1], None), (5, [1, 1, 0, 1], None),
                  (5, [2, 0, 0, 0, 1], [(0, 1), (1, 0), (1, 1), (2, 1), (3, 0)])]
    counters, fields = Counter(), []
    started = time.time()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    for p, modulus, focused in specs:
        F = arithmetic.Field(p, modulus)
        limit = F.q if F.q <= 127 else args.ordinary_j_limit
        if focused is None:
            choices = choose_representatives(F, limit, args.seed)
            mode = ('every j-value other than 0 and 1728' if F.q <= 127 else
                    f'{min(limit,F.q-2)} sampled distinct j-values other than 0 and 1728')
            mode += ', plus every class at j=0 and j=1728 modulo the chosen quadratic twist'
        else:
            choices = [(a, b, None) for a, b in focused if F.nonsingular(a, b)]
            mode = 'five specified prime-subfield coefficient models and their twists'
        rows = []
        for a, b, j in choices:
            assert F.nonsingular(a, b)
            first = curve_check(arithmetic.Curve(F, a, b), counters, args.matrix_check_max_q)
            twist = F.twist(a, b)
            second = curve_check(arithmetic.Curve(F, *twist), counters, args.matrix_check_max_q)
            assert first['d'] == second['d'] and first['t'] == -second['t']
            assert first['kappa_trivial'] == second['kappa_trivial']
            pair_q = {str(k): (first['q_scale'][str(k)]+second['q_scale'][str(k)])/2 for k in DEGREES}
            pair_s = {str(k): (first['pair_unit_scale'][str(k)]+second['pair_unit_scale'][str(k)])/2 for k in DEGREES}
            assert abs(pair_q['2']-first['s']/F.q) < 1e-12 and abs(pair_s['2']-1) < 1e-12
            tau = first['t']/first['s']
            d, s = first['d'], first['s']
            rho3 = d**3*(first['centered_gram']['R3']+second['centered_gram']['R3'])/(2*s**3)
            rho4 = d**4*(first['centered_gram']['R4']+second['centered_gram']['R4'])/(2*s**4)
            delta4 = second['pair_unit_scale']['4']-first['pair_unit_scale']['4']
            delta6 = second['pair_unit_scale']['6']-first['pair_unit_scale']['6']
            assert abs(pair_s['6']-(3*pair_s['4']-2-6*tau*tau+1.5*tau*delta4+rho3)) < 1e-9
            expected8 = (4*pair_s['6']-6*pair_s['4']+3+rho4+2*tau*delta6
                         -6*tau*delta4-6*tau*tau*pair_s['4']+18*tau*tau+3*tau**4)
            assert abs(pair_s['8']-expected8) < 1e-9
            rows.append(dict(a=a, b=b, j=j, twist=twist, single=first, twist_single=second,
                             paired_q_scale=pair_q, paired_unit_scale=pair_s,
                             paired_centered_residuals=dict(rho3=rho3, rho4=rho4)))
            counters['twist_pairs'] += 1
        field = dict(q=F.q, p=p, modulus=modulus, epsilon=F.epsilon, nonsquare=F.delta,
                     mode=mode, models=2*len(rows), stats=summarize(rows), rows=rows)
        fields.append(field)
        print(f'F_{F.q}: {2*len(rows)} models; exact moments 1..8,10,12; PASS', flush=True)
    result = dict(all_passed=True,
        source_revision='439338755f3f5a0dfc68ca410a8e0352c89b941e',
        scope='Finite exact arithmetic checks; normalized decimal summaries are floating point, not proofs of limits.',
        method='Verified invariant-factor coordinates; guarded int64 cyclic convolution; Python-big-int final dots.',
        degrees=list(DEGREES), seed=args.seed, python=platform.python_version(), numpy=np.__version__,
        tested_prime_list=[p for p in PRIMES if p <= args.max_prime],
        arithmetic_checker=args.arithmetic_checker.name,
        arithmetic_sha256=hashlib.sha256(args.arithmetic_checker.read_bytes()).hexdigest(),
        checker_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        sampling_note='Sampled j-values other than 0 and 1728 are distinct within each field. Classes at j=0 and j=1728 and focused F625 models can include isomorphic repetitions. No statistical independence or exhaustive larger-field claim is made.',
        scales=dict(q='gamma*S/sqrt(d*q)', paired_unit='gamma*S/sqrt(d*(q+1-d))',
                    individual_unit='gamma*S/sqrt(d*(N-d)); null if N=d'),
        totals=dict(counters), fields=fields, elapsed_seconds=round(time.time()-started, 3))
    args.output.write_text(json.dumps(result, indent=2)+'\n')
    csv_path = args.output.with_suffix('.csv')
    write_csv(csv_path, fields)
    print(json.dumps(dict(all_passed=True, totals=dict(counters), elapsed_seconds=result['elapsed_seconds'],
                          output=str(args.output), csv=str(csv_path)), indent=2), flush=True)


if __name__ == '__main__':
    main()
