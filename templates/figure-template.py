"""
Figure Template - Academic and NIW evidence chart template.

Usage: copy this file into the relevant chapter or figures directory, then
replace the example code in main() with verified data-binding code.
Mock or synthetic data must never be presented as real evidence.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Professional, color-blind friendly palettes.
COLORS_NATURE = ['#2E86AB', '#A23B72', '#F18F01', '#C73E1D', '#95C623']
COLORS_CELL = ['#4E79A7', '#F28E2B', '#E15759', '#76B7B2', '#59A14F', '#EDC948']
BLUE_GRADIENT = ['#A8DADC', '#6DAEDB', '#457B9D', '#2C5F7C', '#1D3557']
COLORS_COLORBLIND = ['#0077BB', '#33BBEE', '#009988', '#EE7733', '#CC3311', '#EE3377']
COLORS = COLORS_CELL


def setup_plot_style():
    """Configure a clean 450 DPI academic figure style."""
    plt.rcParams.update({
        'font.family': 'sans-serif',
        'font.size': 10,
        'axes.titlesize': 12,
        'axes.labelsize': 10,
        'xtick.labelsize': 9,
        'ytick.labelsize': 9,
        'legend.fontsize': 9,
        'lines.linewidth': 1.5,
        'lines.markersize': 6,
        'axes.linewidth': 1.0,
        'axes.spines.top': False,
        'axes.spines.right': False,
        'axes.grid': True,
        'grid.alpha': 0.3,
        'grid.linewidth': 0.5,
        'legend.frameon': False,
        'legend.loc': 'best',
        'savefig.dpi': 450,
        'savefig.bbox': 'tight',
        'savefig.pad_inches': 0.1,
        'figure.facecolor': 'white',
        'axes.facecolor': 'white',
    })


def save_figure(fig, output_dir, fig_name):
    """Save a figure as PNG and SVG."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    png_path = output_dir / f'{fig_name}.png'
    svg_path = output_dir / f'{fig_name}.svg'
    fig.savefig(png_path, dpi=450, format='png', facecolor='white', edgecolor='none')
    fig.savefig(svg_path, format='svg', facecolor='white', edgecolor='none')

    print('Figure saved:')
    print(f'  - {png_path}')
    print(f'  - {svg_path}')


def plot_line_chart(ax, x, y_dict, xlabel='X axis', ylabel='Y axis', title=None):
    """Draw a line chart."""
    for i, (label, y) in enumerate(y_dict.items()):
        ax.plot(x, y, color=COLORS[i % len(COLORS)], label=label,
                linewidth=1.5, marker='o', markersize=4)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if title:
        ax.set_title(title)
    ax.legend()


def plot_bar_chart(ax, categories, values, xlabel='Category', ylabel='Value', title=None):
    """Draw a bar chart."""
    colors = COLORS[:len(categories)]
    x_pos = np.arange(len(categories))
    bars = ax.bar(x_pos, values, color=colors, edgecolor='white', linewidth=0.5)
    ax.set_xticks(x_pos)
    ax.set_xticklabels(categories)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if title:
        ax.set_title(title)
    return bars


def plot_heatmap(ax, data, xlabel='X axis', ylabel='Y axis', title=None, cmap=None):
    """Draw a heatmap."""
    if cmap is None:
        from matplotlib.colors import LinearSegmentedColormap
        cmap = LinearSegmentedColormap.from_list('custom', BLUE_GRADIENT)

    im = ax.imshow(data, cmap=cmap, aspect='auto')
    plt.colorbar(im, ax=ax)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if title:
        ax.set_title(title)
    return im


def main():
    setup_plot_style()

    # Replace this example with verified data-loading and plotting logic.
    fig, ax = plt.subplots(figsize=(7, 5))
    x = np.linspace(0, 10, 50)
    y_dict = {
        'Model A': np.sin(x) + np.random.normal(0, 0.1, len(x)),
        'Model B': np.cos(x) + np.random.normal(0, 0.1, len(x)),
        'Model C': np.sin(x) * 0.5 + 0.5 + np.random.normal(0, 0.1, len(x)),
    }

    plot_line_chart(ax, x, y_dict, xlabel='Time (s)', ylabel='Amplitude', title='Model Performance Comparison')

    output_dir = Path(__file__).parent
    fig_name = Path(__file__).stem
    save_figure(fig, output_dir, fig_name)
    plt.show()


if __name__ == '__main__':
    main()
