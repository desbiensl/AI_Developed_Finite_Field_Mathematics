#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Plot every recorded individual sixth/eighth moment, without cropping errors.

Reads the exact checker's JSON. The displayed normalized values are decimal
evaluations of exact integer moments. Both axes use logarithmic scales so the
full finite-field range remains visible alongside the Catalan limits.
"""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import ScalarFormatter, NullLocator


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=Path(__file__).with_name('higher_moments_results.json'))
    parser.add_argument('--output-prefix', type=Path, default=Path(__file__).with_name('individual_higher_moments'))
    args = parser.parse_args()
    data = json.loads(args.input.read_text())
    assert data['all_passed']
    records, zero_variance = [], 0
    for field in data['fields']:
        for pair in field['rows']:
            for key in ('single', 'twist_single'):
                row = pair[key]
                moments = row['individual_unit_variance']
                if moments is None:
                    zero_variance += 1
                    continue
                records.append(dict(q=field['q'], d=row['d'], sixth=moments['6'], eighth=moments['8']))
    colors = {1: '#2866A8', 2: '#D97924', 4: '#288568'}
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10,
                         'axes.titlesize': 13, 'axes.labelsize': 11,
                         'axes.spines.top': False, 'axes.spines.right': False,
                         'pdf.fonttype': 42, 'ps.fonttype': 42})
    fig, axes = plt.subplots(1, 2, figsize=(12.8, 6.5))
    fig.subplots_adjust(left=0.075, right=0.985, top=0.79, bottom=0.25, wspace=0.18)
    for ax, name, target, title, ticks in (
        (axes[0], 'sixth', 5, 'Sixth moment', [1, 2, 5, 10, 20, 40]),
        (axes[1], 'eighth', 14, 'Eighth moment', [1, 2, 5, 10, 14, 20, 50, 100, 200])):
        for d, color in colors.items():
            ordinary = [r for r in records if r['d'] == d and r['q'] != 625]
            targeted = [r for r in records if r['d'] == d and r['q'] == 625]
            ax.scatter([r['q'] for r in ordinary], [r[name] for r in ordinary],
                       s=14, c=color, alpha=0.31, edgecolors='none', zorder=3,
                       rasterized=True)
            ax.scatter([r['q'] for r in targeted], [r[name] for r in targeted],
                       s=43, marker='D', c=color, alpha=0.95,
                       edgecolors='#252525', linewidths=0.55, zorder=5)
        ax.axhline(target, color='#343434', linestyle=(0, (5, 3)), linewidth=1.25, zorder=2)
        maximum = max(r[name] for r in records)
        minimum = min(r[name] for r in records)
        ax.set_xscale('log')
        ax.set_yscale('log')
        ax.set_xlim(4.5, 1180)
        ax.set_ylim(minimum/1.18, maximum*1.18)
        ax.set_xticks([5, 13, 37, 125, 625, 1009])
        ax.set_yticks([x for x in ticks if minimum/1.18 <= x <= maximum*1.18])
        ax.xaxis.set_major_formatter(ScalarFormatter())
        ax.yaxis.set_major_formatter(ScalarFormatter())
        ax.yaxis.set_minor_locator(NullLocator())
        ax.grid(which='major', color='#DDE2E7', linewidth=0.7, zorder=0)
        ax.set_title(title, loc='left', fontweight='bold', pad=10)
        ax.set_xlabel('Field size q (log scale)', labelpad=8)
        ax.set_ylabel('Individual moment (log scale)', labelpad=8)
    handles = [Line2D([], [], color=color, marker='o', linestyle='none', markersize=6,
                      label=f'd = {d}') for d, color in colors.items()]
    handles += [Line2D([], [], color='#777777', marker='D', markeredgecolor='#252525',
                       linestyle='none', markersize=6, label='Targeted q = 625')]
    handles += [Line2D([], [], color='#343434', linestyle=(0, (5, 3)), linewidth=1.25,
                       label='Catalan limits 5 and 14')]
    fig.legend(handles=handles, loc='upper center', bbox_to_anchor=(0.54, 0.875),
               ncol=5, frameon=False, handletextpad=0.5, columnspacing=1.6)
    fig.suptitle('Individual spectra: exact unit-variance normalization',
                 x=0.075, y=0.98, ha='left', fontsize=17, fontweight='bold')
    fig.text(0.075, 0.918,
             f'{len(records):,} nonzero-variance spectra from {data["totals"]["models"]:,} checked models; '
             'colors show rational two-torsion order d.', fontsize=10.5, color='#50565D')
    fig.text(0.075, 0.13,
             r'Each spectrum includes its allowed zero coefficients; coefficients are divided by $\sqrt{d(N-d)}$. '
             'The full observed range is shown.', fontsize=9.2, color='#40464D')
    fig.text(0.075, 0.085,
             'Extension fields q = 25, 49, 125 are included; diamonds identify the focused q = 625 probe. '
             'Isomorphic repetitions are retained.', fontsize=9.2, color='#40464D')
    fig.text(0.075, 0.04,
             f'The {zero_variance} zero-variance spectra are omitted from this normalization. '
             'Finite agreement does not prove a limiting distribution.', fontsize=9.2, color='#40464D')
    args.output_prefix.parent.mkdir(parents=True, exist_ok=True)
    for suffix in ('.png', '.pdf'):
        fig.savefig(args.output_prefix.with_suffix(suffix), dpi=240, facecolor='white')
    plt.close(fig)
    print(json.dumps(dict(spectra_plotted=len(records), zero_variance_omitted=zero_variance,
                          sixth_range=[min(r['sixth'] for r in records), max(r['sixth'] for r in records)],
                          eighth_range=[min(r['eighth'] for r in records), max(r['eighth'] for r in records)],
                          png=str(args.output_prefix.with_suffix('.png')),
                          pdf=str(args.output_prefix.with_suffix('.pdf'))), indent=2))


if __name__ == '__main__':
    main()
