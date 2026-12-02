#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Generate the two parameter/character plots used in the supplement (NumPy and Matplotlib)."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "computational-checks"))
from verify_ordinate_laws import cubic_char, cubic_factor
from verify_twist_torsion import Curve, Field

q = 1009
F = Field(q, [0, 1])
cm = Curve(F, 0, 7)
beta = min(x for x in range(2, q) if pow(x, 3, q) == 1)
A = cm.auxiliary_traces()


def trace(P):
    return F.epsilon*cm.t if P is None else A[P[0]]


pairs = []
for P in cm.points:
    rotation = None if P is None else ((beta*P[0]) % q, P[1])
    Q = cm.add(cm.multiply(2, P), rotation)
    if P not in cm.D[1:] and Q not in cm.D[1:]:
        pairs.append((trace(P), trace(Q)))
pairs = np.array(pairs) / np.sqrt(q)
E = Curve(F, 3, 1)
gen = (1, 244)
orbit, P = [], None
for _ in range(E.N):
    orbit.append(P)
    P = E.add(P, gen)
assert P is None and set(orbit) == set(E.points)
omega = np.exp(2j*np.pi/3)
char = cubic_char(F)


def embed(z):
    return z[0]+z[1]*omega


phase_sum = cubic_factor(E, char)
D = embed(phase_sum)
rotation = np.exp(-1j*np.angle(D)/3)
values = [1 if P is None else embed(char[P[1]]) for P in orbit]
zs = np.fft.ifft(values)*E.N*rotation/np.sqrt(q)
fig, (left, right) = plt.subplots(1, 2, figsize=(8.0, 3.65), layout="constrained")
points = dict(s=9, color="#155b76", alpha=.52, edgecolors="none", rasterized=True)
left.scatter(*pairs.T, **points)
left.set(xlabel=r"$a(H_T)/\sqrt{q}$", ylabel=r"$a(H_{\Psi T})/\sqrt{q}$",
         xlim=(-2.1, 2.1), ylim=(-2.1, 2.1), title="Auxiliary trace pairs")
right.scatter(zs.real, zs.imag, **points)
angle = np.linspace(0, 2*np.pi, 601)
boundary = 2*np.exp(1j*angle)+np.exp(-2j*angle)
right.plot(boundary.real, boundary.imag, color="#91492e", lw=1.35, label=r"$SU(3)$ trace boundary")
right.set(xlabel="Real part", ylabel="Imaginary part", xlim=(-1.8,3.2), ylim=(-2.8,2.8),
          title="Cubic Fourier coefficients")
right.legend(loc="upper right", fontsize=7.4, frameon=False)
for ax in (left, right):
    ax.set_aspect("equal")
    ax.spines[["top","right"]].set_visible(False)
    ax.tick_params(labelsize=8)
    ax.title.set_fontsize(11)
fig.savefig(HERE / "trace_distributions.png", dpi=230, facecolor="white")
print(f"{len(pairs)} smooth parameters, {E.N} cubic characters, D = {phase_sum}.")
print(f"Cubic third moment {np.mean(zs**3):.6f}; radial fourth {np.mean(abs(zs)**4):.6f}; "
      f"radial sixth {np.mean(abs(zs)**6):.6f}.")
