---
name: figures-python
description: Use when creating reproducible Python charts for NIW evidence summaries, research papers, experiments, or result sections
---

# Python Figures

Use Python figures for reproducible charts, tables, and evidence visuals.

## Data Manifest Gate

Before plotting, create or update `figures/data-manifest.md` or `plan/data-manifest.md` with:

- Data source
- Owner or provider
- Real vs mock/synthetic status
- Columns and units
- Transformations
- Output file path
- Verification notes

The phrase `data manifest` must appear in the task packet or progress log.

## Mock and Synthetic Data Boundary

Mock or synthetic data may be used only for planning layout, testing code, or showing a placeholder. It must never be presented as real NIW evidence, real experimental results, real citation counts, or real adoption metrics.

## Figure Standards

- Use readable labels and accessible colors.
- Keep axis units explicit.
- Avoid decorative chartjunk.
- Export scripts and image outputs together.
- Record how the figure was generated.

## NIW Use Cases

- Publication or citation trend visualization.
- Patent, software, or adoption timeline.
- Workflow or performance comparison from verified data.
- Exhibit summary chart for attorney review.
