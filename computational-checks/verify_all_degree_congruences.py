#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Exact finite checks for the all-degree moment congruences (Supplement 10).

The written proof covers every r >= 1. This program checks r=1..20, using
arbitrary-precision Python integers. It exhausts symmetric and skew-symmetric
sign matrices of sizes 1..5, samples sizes 6 and 8 with a fixed seed, and checks
the compressed and full elliptic matrices separately on named small fields.
The generic matrix claims concern EACH diagonal of (K K^T)^r. No equality
between different diagonals is assumed until the elliptic translation law is
checked. These finite calculations do not certify the all-degree proof.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
from itertools import product
import json
from math import comb
from pathlib import Path
import platform
import random
import time

import sympy

from verify_twist_torsion import Curve, Field


SEED = 20261202
MAX_R = 20


def multiply(A, B):
    columns = tuple(zip(*B))
    return [[sum(a*b for a, b in zip(row, col)) for col in columns] for row in A]


def transpose(A):
    return [list(row) for row in zip(*A)]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def sign_matrix(n, epsilon, signs):
    K = [[0]*n for _ in range(n)]
    for (i, j), value in zip(((i, j) for i in range(n) for j in range(i+1, n)), signs):
        K[i][j], K[j][i] = value, epsilon*value
    return K


def check_characteristic(K):
    n = len(K)
    actual = [int(c) % 2 for c in sympy.Matrix(K).charpoly().all_coeffs()]
    expected = ([comb(n, j) % 2 for j in range(n+1)] if n % 2 == 0 else
                [comb(n-1, j) % 2 for j in range(n)] + [0])
    assert actual == expected, (n, actual, expected)


def check_matrix(K, epsilon, counters, digest):
    n, a = len(K), len(K)-1
    assert all(K[i][i] == 0 for i in range(n))
    assert all(K[j][i] == epsilon*K[i][j] and abs(K[i][j]) == 1
               for i in range(n) for j in range(n) if i != j)
    check_characteristic(K)
    counters['characteristic_polynomials'] += 1
    H = multiply(K, transpose(K))
    power = identity(n)
    diagonals = []
    for r in range(1, MAX_R+1):
        power = multiply(power, H)
        diagonal = [power[i][i] for i in range(n)]
        assert all(value % 2 == a % 2 for value in diagonal)
        counters['diagonal_mod2_checks'] += n
        if n % 2 == 0:
            assert all((value-a**r) % 4 == 0 for value in diagonal)
            counters['diagonal_mod4_checks'] += n
            if epsilon == -1:
                assert all((value-a**r) % 8 == 0 for value in diagonal)
                counters['diagonal_mod8_checks'] += n
        diagonals.append(diagonal)
        counters['largest_integer_bits'] = max(counters['largest_integer_bits'],
                                               max(abs(v).bit_length() for row in power for v in row))
    digest.update(json.dumps([epsilon, K, diagonals], separators=(',', ':')).encode())
    return diagonals


def check_elliptic(E, counters, digest):
    representatives, seen = [], set()
    for P in E.points:
        if P not in seen:
            representatives.append(P)
            seen.update(E.add(P, S) for S in E.D)
    assert len(representatives) == E.m and len(seen) == E.N
    for S in E.D:
        assert all(int(E.f[E.index[E.add(P, S)]]) == E.kappa[S]*int(E.f[E.index[P]])
                   for P in E.points)
    K = [[int(E.f[E.index[E.add(P, E.negative(Q))]]) for Q in representatives]
         for P in representatives]
    reduced = check_matrix(K, E.F.epsilon, counters, digest)
    L = [[int(x) for x in row] for row in E.convolution_matrix()]
    Hfull = multiply(L, transpose(L))
    power = identity(E.N)
    for r, diagonal in enumerate(reduced, 1):
        power = multiply(power, Hfull)
        full_diagonal = [power[i][i] for i in range(E.N)]
        assert len(set(full_diagonal)) == len(set(diagonal)) == 1
        assert full_diagonal[0] == E.d**(2*r-1)*diagonal[0]
        counters['elliptic_raw_moment_checks'] += 1
    counters['elliptic_models'] += 1
    counters[f'd_{E.d}'] += 1
    counters[f'epsilon_{E.F.epsilon}'] += 1
    counters['zero_function_models'] += int(E.N == E.d)


def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled; do not use Python -O.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path(__file__).resolve().parents[1]/
                        'research/2026-11-29-individual-higher-moments/all_degree_congruences_results.json')
    args = parser.parse_args()
    started = time.monotonic()
    counters, digest = Counter(), hashlib.sha256()
    scopes = []
    for n in range(1, 6):
        for epsilon in (1, -1):
            count = 0
            for signs in product((-1, 1), repeat=n*(n-1)//2):
                check_matrix(sign_matrix(n, epsilon, signs), epsilon, counters, digest)
                count += 1
            scopes.append(dict(size=n, epsilon=epsilon, models=count, exhaustive=True))
            counters['generic_sign_matrices'] += count
    rng = random.Random(SEED)
    for n in (6, 8):
        for epsilon in (1, -1):
            signs_set = set()
            while len(signs_set) < 32:
                signs_set.add(tuple(rng.choice((-1, 1)) for _ in range(n*(n-1)//2)))
            for signs in sorted(signs_set):
                check_matrix(sign_matrix(n, epsilon, signs), epsilon, counters, digest)
            scopes.append(dict(size=n, epsilon=epsilon, models=32, exhaustive=False))
            counters['generic_sign_matrices'] += 32
    fields = []
    for p, modulus in [(5, [0, 1]), (7, [0, 1]), (11, [0, 1]), (13, [0, 1]), (5, [2, 0, 1])]:
        F = Field(p, modulus)
        models = [(a, b) for a in range(F.q) for b in range(F.q) if F.nonsingular(a, b)]
        if F.q == 25:
            models = sorted(rng.sample(models, 24))
        for a, b in models:
            check_elliptic(Curve(F, a, b), counters, digest)
        fields.append(dict(p=p, q=F.q, modulus=modulus, models=len(models), exhaustive=F.q != 25,
                           parameters=models if F.q == 25 else 'all nonsingular short Weierstrass models'))
    result = dict(all_passed=True, scope='Finite exact checks of Supplement 10, Proposition 7; not an all-degree proof.',
                  method='Python arbitrary-precision integer matrix powers; exact SymPy characteristic polynomials.',
                  r_min=1, r_max=MAX_R, moment_degrees=list(range(2, 2*MAX_R+1, 2)), seed=SEED,
                  python=platform.python_version(), sympy=sympy.__version__,
                  source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  arithmetic_sha256=hashlib.sha256(Path(__file__).with_name('verify_twist_torsion.py').read_bytes()).hexdigest(),
                  data_sha256=digest.hexdigest(), counts=dict(counters), sign_matrix_scopes=scopes, fields=fields,
                  elapsed_seconds=round(time.monotonic()-started, 3))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({'all_passed':True, 'counts':dict(counters), 'elapsed_seconds':result['elapsed_seconds']},indent=2))


if __name__ == '__main__':
    main()
