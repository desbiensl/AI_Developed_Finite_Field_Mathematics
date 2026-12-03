#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Exact checks of twist-paired fourth moments and torsion spectral compression.

Uses a separate table-based finite-field/group-law implementation, including
nonprime fields. Tests are finite evidence, not a formal proof. NumPy is used
for exact integer matrix products and optional floating-point eigenvalue checks.
Run with assertions enabled. The default covers all nonsingular short models
over primes 5..43, F25 and F49, plus 128 twist-closed sampled models over F125.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import platform
import random
import time

import numpy as np


class Field:
    """Polynomial-basis F_(p^n); integers encode base-p coefficient vectors."""

    def __init__(self, p: int, modulus: list[int]):
        self.p, self.modulus = p, modulus
        self.n = len(modulus) - 1
        self.q = p ** self.n
        q, n = self.q, self.n
        digits = [[(a // p**i) % p for i in range(n)] for a in range(q)]

        def encode(v):
            return sum((v[i] % p) * p**i for i in range(n))

        self.add = [[encode([x+y for x, y in zip(dx, dy)])
                     for dy in digits] for dx in digits]
        self.neg = [encode([-x for x in dx]) for dx in digits]
        self.sub = [[self.add[x][self.neg[y]] for y in range(q)]
                    for x in range(q)]
        self.mul = [[0]*q for _ in range(q)]
        for x, dx in enumerate(digits):
            for y, dy in enumerate(digits):
                v = [0]*(2*n-1)
                for i in range(n):
                    for j in range(n):
                        v[i+j] += dx[i]*dy[j]
                for k in range(2*n-2, n-1, -1):
                    for j in range(n):
                        v[k-n+j] -= v[k]*modulus[j]
                self.mul[x][y] = encode(v)
        self.inv = [0]+[self.power(x, q-2) for x in range(1, q)]
        assert all(self.mul[x][self.inv[x]] == 1 for x in range(1, q))
        self.chi = [0]+[1 if self.power(x, (q-1)//2) == 1 else -1
                        for x in range(1, q)]
        assert all(self.power(x, (q-1)//2) in (1, p-1)
                   for x in range(1, q))
        self.epsilon = self.chi[p-1]
        self.delta = next(x for x in range(1, q) if self.chi[x] == -1)

    def c(self, integer: int) -> int:
        return integer % self.p

    def power(self, x: int, exponent: int) -> int:
        value = 1
        while exponent:
            if exponent & 1:
                value = self.mul[value][x]
            x = self.mul[x][x]
            exponent >>= 1
        return value

    def nonsingular(self, a: int, b: int) -> bool:
        return self.add[self.mul[self.c(4)][self.power(a, 3)]][
            self.mul[self.c(27)][self.power(b, 2)]] != 0

    def twist(self, a: int, b: int) -> tuple[int, int]:
        return (self.mul[self.power(self.delta, 2)][a],
                self.mul[self.power(self.delta, 3)][b])


class Curve:
    def __init__(self, field: Field, a: int, b: int):
        self.F, self.a, self.b = field, a, b
        F, q = field, field.q
        plus, mul = F.add, F.mul
        self.g = [plus[plus[mul[mul[x][x]][x]][mul[a][x]]][b]
                  for x in range(q)]
        self.roots = [x for x in range(q) if self.g[x] == 0]
        square_roots = [[] for _ in range(q)]
        for y in range(q):
            square_roots[mul[y][y]].append(y)
        self.points = [None]+[(x, y) for x in range(q)
                              for y in square_roots[self.g[x]]]
        self.index = {P: i for i, P in enumerate(self.points)}
        self.N = len(self.points)
        self.t = q+1-self.N
        self.D = [None]+[(e, 0) for e in self.roots]
        self.d = len(self.D)
        self.m = self.N//self.d
        self.f = np.array([0 if P is None else F.chi[P[1]]
                           for P in self.points], dtype=np.int64)
        self.kappa = {None: 1, **{(e, 0): F.chi[F.neg[self.derivative(e)]]
                                 for e in self.roots}}
        assert self.N % self.d == 0
        assert int(self.f @ self.f) == self.N-self.d

    def derivative(self, e: int) -> int:
        F = self.F
        return F.add[F.mul[F.c(3)][F.mul[e][e]]][self.a]

    def negative(self, P):
        return None if P is None else (P[0], self.F.neg[P[1]])

    def add(self, P, Q):
        if P is None:
            return Q
        if Q is None:
            return P
        F = self.F
        plus, sub, mul = F.add, F.sub, F.mul
        x, y = P
        z, w = Q
        if x == z:
            if plus[y][w] == 0:
                return None
            slope = mul[self.derivative(x)][F.inv[mul[F.c(2)][y]]]
        else:
            slope = mul[sub[w][y]][F.inv[sub[z][x]]]
        X = sub[sub[mul[slope][slope]][x]][z]
        return X, sub[mul[slope][sub[x][X]]][y]

    def multiply(self, n: int, P):
        result = None
        while n:
            if n & 1:
                result = self.add(result, P)
            P = self.add(P, P)
            n >>= 1
        return result

    def auxiliary_traces(self):
        F = self.F
        return {u: -1-sum(F.chi[F.mul[F.sub[x][u]][self.g[x]]]
                           for x in range(F.q))
                for u in range(F.q) if self.g[u] != 0}

    def cubic_trace(self, e: int, u: int):
        F = self.F
        c = F.add[self.a][F.mul[e][e]]
        return -sum(F.chi[F.mul[F.sub[x][u]][
            F.add[F.add[F.mul[x][x]][F.mul[e][x]]][c]]]
            for x in range(F.q))

    def nica_trace(self, u: int):
        F = self.F
        c = self.g[u]
        d0 = self.derivative(u)
        linear = F.mul[F.c(3)][F.mul[u][c]]
        const = F.mul[c][c]
        return -sum(F.chi[F.add[F.add[F.add[
            F.mul[F.mul[x][x]][x]][F.mul[d0][F.mul[x][x]]]][
            F.mul[linear][x]]][const]] for x in range(F.q))

    def convolution_matrix(self):
        return np.array([[self.f[self.index[self.add(P, self.negative(Q))]]
                          for Q in self.points] for P in self.points],
                        dtype=np.int64)


def binary_rank(matrix: np.ndarray) -> int:
    rows = [sum((int(x) & 1) << j for j, x in enumerate(row)) for row in matrix]
    rank = 0
    for j in range(matrix.shape[1]):
        pivot = next((i for i in range(rank, len(rows)) if (rows[i] >> j) & 1), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(rank+1, len(rows)):
            if (rows[i] >> j) & 1:
                rows[i] ^= rows[rank]
        rank += 1
    return rank


def check_curve(E: Curve, counts: Counter, numerical: bool):
    F, q, d, m = E.F, E.F.q, E.d, E.m
    L = E.convolution_matrix()
    # L f is convolution f*f = epsilon*C for the report's +shift correlation.
    C = F.epsilon*(L @ E.f)
    assert int(C[0]) == E.N-d
    fourth = int(C @ C)
    A = E.auxiliary_traces()
    U = set(A)
    V = (q+1)*(q+1-d)-E.t**2
    assert sum(x*x for x in A.values()) == V
    assert all((q+1-x) % d == 0 for x in A.values())
    assert all(E.nica_trace(u) == A[u] for u in U)
    counts['quartic_cubic_trace_checks'] += len(U)
    tau = {None: {u: u for u in U}}
    B = {None: A}
    for S in E.D[1:]:
        e = S[0]
        c = E.derivative(e)
        tau[S] = {u: F.add[e][F.mul[c][F.inv[F.sub[u][e]]]] for u in U}
        assert set(tau[S].values()) == U
        B[S] = {u: F.chi[F.sub[u][e]]*E.cubic_trace(e, u) for u in U}
        assert all(B[S][u] == E.kappa[S]*A[tau[S][u]] for u in U)
        assert sum(tau[S][u] == u for u in U) == 1+F.chi[c]
        counts['torsion_trace_transformations'] += len(U)
    Z = {S: sum(A[u]*B[S][u] for u in U) for S in E.D}
    assert all(Z[S]**2 <= 64*q**3 for S in E.D[1:])
    for S in E.D:
        for T in E.D:
            R = E.add(S, T)
            assert E.kappa[S]*E.kappa[T] == E.kappa[R]
            assert all(tau[S][tau[T][u]] == tau[R][u] for u in U)
            assert sum(B[S][u]*B[T][u] for u in U) == Z[R]
            counts['gram_pair_checks'] += 1
    correction = sum(Z[S] for S in E.D[1:])
    trace_sum = {u: sum(B[S][u] for S in E.D) for u in U}
    assert all(value % d == 0 for value in trace_sum.values())
    assert sum(value*value for value in trace_sum.values()) == d*(V+correction)
    rank_num = len(U)+sum(E.kappa[S]*(1+F.chi[E.derivative(S[0])]) for S in E.D[1:])
    assert rank_num % d == 0
    unseen, orbit_rank = set(U), 0
    while unseen:
        u = min(unseen)
        orbit_rank += all(E.kappa[S] == 1 for S in E.D if tau[S][u] == u)
        unseen.difference_update(tau[S][u] for S in E.D)
    assert orbit_rank == rank_num//d
    if orbit_rank == 0:
        assert all(value == 0 for value in trace_sum.values())
    for i, T in enumerate(E.points):
        if T in E.kappa:
            assert int(C[i]) == E.kappa[T]*(E.N-d)
        else:
            assert int(C[i]) == -F.epsilon*trace_sum[T[0]]
            assert int(C[i]) % d == 0 and (int(C[i])//d-m) % 2 == 0
            twice = E.add(T, T)
            if F.epsilon == -1 and twice in E.kappa and twice is not None:
                assert int(C[i]) == 0
                counts['order_four_zero_checks'] += 1
            counts['non_torsion_correlations'] += 1

    # Choose a section of G/D and verify the signed block reconstruction of L, with compressed operator dK.
    reps, coset, signs = [], [-1]*E.N, [0]*E.N
    for P in E.points:
        if coset[E.index[P]] >= 0:
            continue
        j = len(reps)
        reps.append(P)
        for S in E.D:
            i = E.index[E.add(P, S)]
            coset[i], signs[i] = j, E.kappa[S]
    assert len(reps) == m
    ri = [E.index[P] for P in reps]
    K = L[np.ix_(ri, ri)]
    assert np.array_equal(K.T, F.epsilon*K)
    assert np.all(np.diag(K) == 0)
    assert np.all((K+np.eye(m, dtype=np.int64))**2 == 1)
    cc, ss = np.array(coset), np.array(signs, dtype=np.int64)
    assert np.array_equal(L, ss[:, None]*ss[None, :]*K[np.ix_(cc, cc)])
    gram = K @ K.T
    assert all(int(C[E.index[E.add(Q, E.negative(P))]]) == d*int(gram[i, j])
               for i, P in enumerate(reps) for j, Q in enumerate(reps))
    assert fourth*m == d**3*int(np.sum(gram*gram))
    assert fourth == d**3*int(gram[0] @ gram[0])
    assert fourth % d**3 == 0
    reduced_fourth = fourth//d**3
    if m % 2:
        assert (reduced_fourth-m*(m-1)) % 8 == 0
    else:
        assert reduced_fourth % 4 == 1
        if F.epsilon == -1:
            assert reduced_fourth % 8 == 1
    assert binary_rank(K) == m-(m % 2)
    extra_zero = 0
    exceptional_sum = None
    if m % 2:
        rho = [E.kappa[E.multiply(m, P)] for P in E.points]
        exceptional_sum = int(E.f @ np.array(rho, dtype=np.int64))
        rv = np.array([rho[i] for i in ri], dtype=np.int64)
        assert np.array_equal(d*(K @ rv), exceptional_sum*rv)
        extra_zero = int(exceptional_sum == 0)
        if F.epsilon == -1:
            assert extra_zero == 1
        else:
            assert (exceptional_sum//d-(m-1)) % 4 == 0
            if m % 4 == 3:
                assert extra_zero == 0
    counts['compression_models'] += 1
    counts['additional_zero_models'] += extra_zero
    if E.N == d:
        counts['zero_function_models'] += 1
    zero_count = E.N-m+extra_zero
    eigen_error = 0.0
    if numerical:
        factor = 1 if F.epsilon == 1 else -1j
        small_eigs = np.linalg.eigvalsh(factor*K)
        full_eigs = np.linalg.eigvalsh(factor*L)
        predicted = np.sort(np.concatenate((d*small_eigs, np.zeros(E.N-m))))
        eigen_error = float(np.max(np.abs(full_eigs-predicted)))
        assert eigen_error < 1e-9
        assert int(np.sum(np.abs(full_eigs) < 1e-8)) == zero_count
        assert abs(float(np.sum(full_eigs**4)/E.N)-fourth) <= 1e-9*max(1, fourth)
        counts['numerical_spectrum_checks'] += 1
    counts['models'] += 1
    counts['d_'+str(d)] += 1
    return dict(N=E.N, t=E.t, d=d, m=m, fourth=fourth,
                correction=correction, Z={str(S[0]): Z[S] for S in E.D[1:]},
                kappa={str(S[0]): E.kappa[S] for S in E.D[1:]},
                largest_correction_ratio=max([abs(Z[S])/q**1.5 for S in E.D[1:]] or [0.0]),
                projection_rank=orbit_rank, zero_count=zero_count,
                exceptional_sum=exceptional_sum, eigen_error=eigen_error, A=A)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-prime', type=int, default=43)
    parser.add_argument('--no-extensions', action='store_true')
    parser.add_argument('--no-numerical', action='store_true')
    parser.add_argument('--output', type=Path, default=Path(__file__).resolve().parents[1]/
                        'research/2026-11-28-twist-torsion/twist_torsion_results.json')
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit('Assertions must be enabled; do not use Python -O.')
    started = time.time()
    specs = [(p, [0, 1], 'exhaustive') for p in range(5, args.max_prime+1)
             if all(p % d for d in range(2, int(p**0.5)+1))]
    if not args.no_extensions:
        specs += [(5, [2, 0, 1], 'exhaustive'), (7, [1, 0, 1], 'exhaustive'),
                  (5, [1, 1, 0, 1], '128 sampled models, closed under chosen twist')]
    totals, fields, examples = Counter(), [], []
    digest = hashlib.sha256()
    max_error = 0.0
    max_correction_ratio = 0.0
    for p, modulus, mode in specs:
        F = Field(p, modulus)
        q = F.q
        candidates = [(a, b) for a in range(q) for b in range(q) if F.nonsingular(a, b)]
        assert len(candidates) == q*(q-1)
        if mode != 'exhaustive':
            rng = random.Random(20261128)
            rng.shuffle(candidates)
            chosen = set()
            for pair in candidates:
                chosen.add(pair)
                chosen.add(F.twist(*pair))
                # Repeated chosen twist returns an isomorphic model, not always
                # the identical coefficients: close the entire coefficient orbit.
                todo = list(chosen)
                while todo:
                    z = F.twist(*todo.pop())
                    if z not in chosen:
                        chosen.add(z)
                        todo.append(z)
                if len(chosen) >= 128:
                    break
            candidates = sorted(chosen)
            mode = f'{len(candidates)} sampled models, closed under chosen twist'
        counts, records = Counter(), {}
        for index, (a, b) in enumerate(candidates):
            numerical = not args.no_numerical and (q <= 19 or index % 97 == 0)
            row = check_curve(Curve(F, a, b), counts, numerical)
            records[a, b] = row
            max_error = max(max_error, row['eigen_error'])
            max_correction_ratio = max(max_correction_ratio, row['largest_correction_ratio'])
            digest.update(json.dumps([q, a, b, row['fourth'], row['correction'],
                                      row['zero_count']], separators=(',', ':')).encode())
        for (a, b), row in records.items():
            twist = records[F.twist(a, b)]
            assert row['d'] == twist['d'] and row['t'] == -twist['t']
            assert row['correction'] == twist['correction']
            assert all(twist['A'][F.mul[F.delta][u]] == value for u, value in row['A'].items())
            d = row['d']
            pair4 = row['fourth']+twist['fourth']
            predicted = 2*d*((q+1-d)*(2*q+2-d)+row['correction'])
            assert pair4 == predicted
            counts['twist_comparisons'] += 1
            if (q == 11 and (a, b) in [(0, 1), (1, 0), (1, 2)]) or (q == 7 and (a, b) == (3, 0)):
                examples.append(dict(q=q, a=a, b=b, delta=F.delta,
                                     twist_coefficients=F.twist(a, b), pair_fourth=pair4,
                                     twist_fourth=twist['fourth'],
                                     **{k: v for k, v in row.items() if k != 'A'}))
        totals.update(counts)
        fields.append(dict(q=q, p=p, modulus=modulus, mode=mode, counts=dict(counts)))
        print(f'F_{q}: {len(records)} models, d=1/2/4: '
              f'{counts["d_1"]}/{counts["d_2"]}/{counts["d_4"]}; PASS', flush=True)
    result = dict(scope='Exact finite checks, not a formal proof; eigenvalue checks are numerical.',
                  source_revision='8b4e0a9', python=platform.python_version(), numpy=np.__version__,
                  totals=dict(totals), fields=fields, examples=examples,
                  maximum_absolute_eigenvalue_error=max_error,
                  maximum_absolute_Ze_over_q_three_halves=max_correction_ratio,
                  data_sha256=digest.hexdigest(), all_passed=True,
                  elapsed_seconds=round(time.time()-started, 3))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'totals': dict(totals), 'all_passed': True,
                      'seconds': result['elapsed_seconds'], 'output': str(args.output)}, indent=2))


if __name__ == '__main__':
    main()
