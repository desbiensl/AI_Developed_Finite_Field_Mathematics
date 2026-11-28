#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Render a scientific figure from the saved exact verification report."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
report = json.loads((root / 'extension_results.json').read_text())
example = next(e for e in report['finite']['examples'] if e['p'] == 31)
q = example['p']
values = [example['M4'] / q**2, example['twist_M4'] / q**2,
          example['sum_M4'] / (2*q**2)]
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10,
                     'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.titleweight': 'bold', 'axes.labelcolor': '#253348',
                     'text.color': '#253348', 'xtick.color': '#253348',
                     'ytick.color': '#253348'})
fig, axes = plt.subplots(1, 2, figsize=(10, 3.8), constrained_layout=True)
axes[0].bar(['Curve E\nN = 21', 'Quadratic twist\nN = 43', 'Equal mixture'],
            values, color=['#4979a5', '#d7934b', '#258977'], width=.65)
axes[0].axhline(2, color='#667180', linestyle='--', linewidth=1.1)
for i, value in enumerate(values):
    axes[0].text(i, value+.08, f'{value:.3f}', ha='center', fontsize=10)
axes[0].set_ylim(0, 3.8)
axes[0].set_ylabel(r'Fourth moment of $|S|/\sqrt{q}$')
axes[0].set_title(r'Exact example over $\mathbb{F}_{31}$', loc='left')
ps = [r['prime'] for r in report['finite']['per_prime']]
axes[1].plot(ps, [2+1/p for p in ps], 'o-', color='#258977', markersize=4,
             label=r'Paired identity: $2+1/q$')
axes[1].axhline(2, color='#667180', linestyle='--', label='Semicircle fourth moment: 2')
axes[1].set_xlabel('Prime field size q')
axes[1].set_ylabel('Equal-mixture fourth moment')
axes[1].set_ylim(1.99, 2.22)
axes[1].set_title('Every tested odd-order model', loc='left')
axes[1].legend(frameon=False, fontsize=8.5, loc='upper right')
axes[1].grid(axis='y', alpha=.18)
fig.savefig(root / 'twist_fourth_moment.pdf', bbox_inches='tight')
fig.savefig(root / 'twist_fourth_moment.png', dpi=170, bbox_inches='tight')
plt.close(fig)
