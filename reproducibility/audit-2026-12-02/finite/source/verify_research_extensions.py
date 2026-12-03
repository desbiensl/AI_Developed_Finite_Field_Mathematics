#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check the November 2026 research extensions using independent finite arithmetic.

Exhausts short Weierstrass models over prime fields through --max-prime.
Checks twist-paired fourth moments, full-parameter trace moments, all-group
autocorrelation formulas, rational two-torsion translation covariance, and
Hessian conjugacy. These finite tests do not constitute a general formal proof.
No archived outputs or existing scripts are modified.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import platform
import time

import numpy as np
import sympy as sp

Point = tuple[int, int] | None


def primes_through(n: int) -> list[int]:
    return [p for p in range(5, n + 1)
            if all(p % d for d in range(2, math.isqrt(p) + 1))]


class Curve:
    """Small exact prime-field curve; no imports from the original checkers."""

    def __init__(self, p: int, a: int, b: int):
        self.p, self.a, self.b = p, a % p, b % p
        self.chi = [0] + [1 if pow(x, (p - 1) // 2, p) == 1 else -1
                          for x in range(1, p)]
        self.inv = [0] + [pow(x, -1, p) for x in range(1, p)]
        self.g = [(x * x * x + a * x + b) % p for x in range(p)]
        self.roots = [x for x, z in enumerate(self.g) if z == 0]
        square_roots = [[] for _ in range(p)]
        for y in range(p):
            square_roots[y * y % p].append(y)
        self.points: list[Point] = [None] + [
            (x, y) for x, z in enumerate(self.g) for y in square_roots[z]
        ]
        self.N = len(self.points)
        self.trace = p + 1 - self.N
        self.d = 1 + len(self.roots)
        self.epsilon = self.chi[p - 1]
        self.f = {P: 0 if P is None else self.chi[P[1]] for P in self.points}
        assert sum(v * v for v in self.f.values()) == self.N - self.d

    def character(self, x: int) -> int:
        return self.chi[x % self.p]

    def add(self, P: Point, Q: Point) -> Point:
        if P is None:
            return Q
        if Q is None:
            return P
        x, y = P
        z, w = Q
        p = self.p
        if x == z:
            if (y + w) % p == 0:
                return None
            slope = (3 * x * x + self.a) * self.inv[2 * y % p] % p
        else:
            slope = (w - y) * self.inv[(z - x) % p] % p
        X = (slope * slope - x - z) % p
        return X, (slope * (x - X) - y) % p

    def multiply(self, n: int, P: Point) -> Point:
        result = None
        while n:
            if n & 1:
                result = self.add(result, P)
            P = self.add(P, P)
            n >>= 1
        return result

    def noncyclic(self) -> bool:
        # A finite elliptic group has rank at most two; detect a full l-torsion.
        for ell in range(2, math.isqrt(self.N) + 1):
            if self.N % (ell * ell) == 0 and all(
                ell % t for t in range(2, math.isqrt(ell) + 1)
            ):
                if sum(self.multiply(ell, P) is None for P in self.points) > ell:
                    return True
        return False

    def correlations(self) -> dict[Point, int]:
        return {T: sum(self.f[P] * self.f[self.add(P, T)] for P in self.points)
                for T in self.points}

    def auxiliary_trace(self, u: int) -> int:
        # Smooth monic quartic has TWO rational points at infinity.
        assert self.g[u] != 0
        return -1 - sum(self.character((x - u) * self.g[x])
                        for x in range(self.p))

    def cubic_trace(self, e: int, u: int) -> int:
        # g(x)/(x-e) = x^2 + e*x + (a+e^2), identically since g(e)=0.
        return -sum(self.character((x - u) *
                    (x * x + e * x + self.a + e * e))
                    for x in range(self.p))


def symbolic_checks() -> dict:
    t, b = sp.symbols("t b", nonzero=True)
    j = sp.symbols("j")
    F = -(t + 4 * b) ** 3 / (27 * t ** 2)
    H = -(j - 6912) ** 3 / (27 * j ** 2)
    L = -1728 * t / b
    assert sp.cancel(-1728 * F / b - H.subs(j, L)) == 0
    c = -1728 / b
    atom = (t + 4 * b) ** 3 - 108 * b * t ** 2
    hessian_atom = (j - 6912) ** 3 + 186624 * j ** 2
    assert sp.cancel(c ** 3 * atom.subs(t, j / c) - hessian_atom) == 0
    assert sp.cancel(H - 6912 + hessian_atom / (27 * j ** 2)) == 0
    x, e, a, u = sp.symbols("x e a u")
    g = x ** 3 + a * x - e ** 3 - a * e
    assert sp.expand(g - (x - e) * (x * x + e * x + a + e * e)) == 0
    assert sp.expand(a*a - 3*a*e*e - 9*(-e**3-a*e)*e - (a+3*e*e)**2) == 0
    q, tr = sp.symbols("q tr")
    assert sp.expand((q - tr) ** 2 + (q + tr) ** 2
                     + 2 * (q * q + q - tr * tr) - (4 * q * q + 2 * q)) == 0
    return {"Hessian_conjugacy_for_general_b": True,
            "Hessian_Kummer_atom_scaling": True,
            "Hessian_atom_preimage_identity": True,
            "two_torsion_cubic_factor": True,
            "nonzero_j_numerator_at_two_torsion": True,
            "twist_fourth_moment_simplification": True}


def hessian_toy_cycle() -> dict:
    p = 43
    E = Curve(p, 0, 7)
    c = -1728 * pow(7, -1, p) % p
    states = {c * P[0] ** 3 % p for P in E.points if P is not None}
    def H(j: int) -> int | None:
        return None if j == 0 else -(j - 6912) ** 3 * pow(27 * j * j, -1, p) % p
    cycle = [10, 40, 37, 20, 38]
    assert E.N == 31 and states == set(cycle)
    assert [H(j) for j in cycle] == cycle[1:] + cycle[:1]
    counts = [sum(H(j) == target for j in range(p)) for target in cycle]
    assert counts == [1] * len(cycle)
    # Infinity maps to infinity and is not an additional predecessor here.
    return dict(p=p, curve=[0, 7], group_order=E.N, isolated_cycle=cycle,
                rational_predecessor_counts=counts)


def check_all(max_prime: int, numerical: bool) -> dict:
    digest = hashlib.sha256()
    rows = []
    totals = dict(models=0, odd_models=0, even_models=0, noncyclic_odd_models=0,
                  non_two_torsion_shifts=0, two_torsion_shifts=0,
                  full_parameter_trace_values=0, twist_comparisons=0,
                  spectral_matrix_checks=0)
    max_spectral_error = 0.0
    max_additive_coefficient = 0.0
    examples = []
    torsion_counterexamples = []
    for p in primes_through(max_prime):
        counters = dict.fromkeys(totals, 0)
        odd_records = {}
        nonsquare = next(d for d in range(2, p) if pow(d, (p - 1) // 2, p) == p - 1)
        for a in range(p):
            for b in range(p):
                if (4 * a ** 3 + 27 * b ** 2) % p == 0:
                    continue
                E = Curve(p, a, b)
                corr = E.correlations()
                assert corr[None] == E.N - E.d
                A = {u: E.auxiliary_trace(u) for u in range(p) if E.g[u] != 0}
                for val in A.values():
                    assert val * val <= 4 * p
                for T in E.points[1:]:
                    u, v = T
                    if v == 0:
                        kappa = E.character(-(3 * u * u + a))
                        assert corr[T] == kappa * (E.N - E.d), (p, a, b, T)
                        assert all(E.f[E.add(P, T)] == kappa * E.f[P]
                                   for P in E.points)
                        counters["two_torsion_shifts"] += 1
                        if corr[T] ** 2 > 4 * p and len(torsion_counterexamples) < 5:
                            torsion_counterexamples.append(dict(
                                p=p, a=a, b=b, N=E.N, rational_two_torsion=E.d,
                                shift=T, correlation=corr[T], Hasse_square_bound=4*p))
                    else:
                        rhs = A[u]
                        for e in E.roots:
                            ktrace = E.cubic_trace(e, u)
                            assert ktrace * ktrace <= 4 * p
                            rhs += E.character(u - e) * ktrace
                        assert corr[T] == -E.epsilon * rhs, (p, a, b, T, corr[T], rhs)
                        assert corr[T] ** 2 <= 4 * E.d * E.d * p
                        counters["non_two_torsion_shifts"] += 1
                    digest.update(f"{p},{a},{b},{u},{v},{corr[T]}\n".encode())
                counters["models"] += 1
                if E.d == 1:
                    counters["odd_models"] += 1
                    counters["noncyclic_odd_models"] += int(E.noncyclic())
                    assert sum(A.values()) == -p
                    assert sum(z * z for z in A.values()) == p * p + p - E.trace ** 2
                    assert all((p + 1 - z) % 2 == 1 for z in A.values())
                    counters["full_parameter_trace_values"] += p
                    fourth = sum(z * z for z in corr.values())
                    assert fourth == (E.N - 1) ** 2 + sum(A[P[0]] ** 2
                                                         for P in E.points[1:])
                    odd_records[a, b] = dict(N=E.N, trace=E.trace, fourth=fourth,
                                              A=A, second=E.N-1)
                    if numerical:
                        # The regular convolution matrix treats noncyclic groups too.
                        mat = np.array([[E.f[E.add(P, None if Q is None
                                           else (Q[0], -Q[1] % p))]
                                         for Q in E.points] for P in E.points], dtype=float)
                        hermitian = mat if E.epsilon == 1 else -1j * mat
                        assert np.allclose(hermitian, hermitian.conj().T)
                        spectrum = np.linalg.eigvalsh(hermitian)
                        direct_fourth = float(np.mean(spectrum ** 4))
                        error = abs(direct_fourth - fourth) / max(1, fourth)
                        assert error < 5e-12
                        max_spectral_error = max(max_spectral_error, error)
                        counters["spectral_matrix_checks"] += 1
                        # Unitary additive Fourier transform of A(u)/sqrt(p).
                        additive = np.fft.fft(np.array([A[u] for u in range(p)])) / p
                        assert abs(additive[0] + 1) < 1e-10
                        assert np.max(np.abs(additive)) <= 3 + 1e-10
                        assert abs(float(np.sum(abs(additive) ** 2))
                                   - (p + 1 - E.trace ** 2 / p)) < 1e-8
                        max_additive_coefficient = max(max_additive_coefficient,
                                                       float(np.max(np.abs(additive))))
                else:
                    counters["even_models"] += 1
        for (a, b), rec in odd_records.items():
            at = a * nonsquare ** 2 % p
            bt = b * nonsquare ** 3 % p
            twist = odd_records[at, bt]
            assert twist["trace"] == -rec["trace"]
            assert rec["fourth"] + twist["fourth"] == 4 * p * p + 2 * p
            assert rec["second"] + twist["second"] == 2 * p
            assert all(rec["A"][u] == twist["A"][nonsquare * u % p]
                       for u in range(p))
            counters["twist_comparisons"] += 1
            if (p, a, b) in [(7, 0, 2), (31, 0, 7), (43, 0, 7)]:
                examples.append(dict(p=p, a=a, b=b, N=rec["N"], trace=rec["trace"],
                                     nonsquare=nonsquare, twist_a=at, twist_b=bt,
                                     twist_N=twist["N"], M4=rec["fourth"],
                                     twist_M4=twist["fourth"],
                                     sum_M4=rec["fourth"]+twist["fourth"],
                                     normalized_equal_mixture_fourth=2+1/p))
        for key in totals:
            totals[key] += counters[key]
        rows.append({"prime": p, **counters})
        print(f"p={p}: {counters['models']} models, {counters['odd_models']} odd, "
              f"{counters['non_two_torsion_shifts']} non-2-torsion shifts: PASS", flush=True)
    return dict(totals=totals, per_prime=rows, examples=examples,
                even_order_counterexamples=torsion_counterexamples,
                maximum_relative_spectral_fourth_error=max_spectral_error,
                maximum_normalized_additive_Fourier_coefficient=max_additive_coefficient,
                numerical_spectral_tolerance=5e-12 if numerical else None,
                data_sha256=digest.hexdigest(), all_passed=True)


def main() -> None:
    if not __debug__:
        raise RuntimeError("Assertions must remain enabled; do not use -O or -OO.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-prime", type=int, default=43)
    parser.add_argument("--no-numerical", action="store_true")
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[1]
                        / "research" / "2026-11-review" / "extension_results.json")
    args = parser.parse_args()
    if args.max_prime < 5:
        parser.error("--max-prime must be at least 5")
    start = time.monotonic()
    report = dict(scope="Finite prime-field and symbolic consistency checks, not a formal proof.",
                  source_revision="286d1c598fc63652b94f44b3cdfa9d4ab99bf1b8",
                  python=platform.python_version(), numpy=np.__version__, sympy=sp.__version__,
                  max_prime=args.max_prime, symbolic=symbolic_checks(),
                  hessian_toy_cycle=hessian_toy_cycle(),
                  finite=check_all(args.max_prime, not args.no_numerical))
    report["elapsed_seconds"] = round(time.monotonic() - start, 3)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(f"ALL CHECKS PASSED: {args.output}", flush=True)


if __name__ == "__main__":
    main()
