---
name: latex-output
description: Use when converting NIW research papers, technical appendices, or academic manuscripts into LaTeX output
---

# LaTeX Output

Use this skill when the user needs `.tex` files, a compilable PDF, or adaptation to a journal, conference, institutional, or attorney-provided template.

## Template Gate

If `latex-templates/` contains `.cls`, `.sty`, `.tex`, or bibliography style files, inspect the template before writing output. Do not overwrite original templates.

## Output Structure

Typical output:

- `main.tex`
- `chapters/*.tex`
- `refs.bib` when verified bibliography exists
- `figures/` for generated figure files

## NIW and Evidence Rules

LaTeX formatting does not relax evidence requirements. Keep citation traceability, exhibit references, and claim boundaries intact. Do not add references or results simply to satisfy formatting.

## Checks

- Template commands are preserved.
- Chapter files match the locked outline.
- Bibliography entries are verified.
- Figures compile with correct paths.
- User instructions are not included in the manuscript body.
