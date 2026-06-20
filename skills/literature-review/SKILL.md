---
name: literature-review
description: Use when searching, organizing, synthesizing, or citing literature for NIW and research writing
---

# Literature Review

Use this skill to build a traceable evidence base. It supports evidence claim mapping, citation slot planning, and literature synthesis for NIW materials and academic papers.

## Core Rule

Never fabricate citations. If a source cannot be verified, mark it as unverified and do not cite it as fact.

## Evidence-Claim Mapping

Create or update an evidence map with one row per source:

| Source ID | Citation | Source type | Key fact | Supported claim | Citation slot | Risk |
|---|---|---|---|---|---|---|

The mapping must show the evidence claim relationship directly. A broad field statement is not enough.

## Citation Slot Planning

Before drafting, decide where each citation belongs:

- Background context
- Field importance
- Current limitation
- Applicant contribution
- Independent recognition
- Method support
- Results support
- Future-work rationale

Use the phrase `citation slot` in task packets and blueprints so later review can check placement.

## Search Commands

Representative literature search:

```bash
python3 scripts/scholar_search.py "public health AI risk prediction" --sources crossref --year 2020-2024 --limit 20 --format json
```

Export BibTeX:

```bash
python3 scripts/scholar_search.py "transformer attention" --format bibtex --output refs.bib
```

## NIW Literature Use

For NIW documents, literature can establish field importance or technical context, but it cannot prove the applicant's personal achievements unless it directly cites, uses, reviews, or discusses the applicant's work. Separate field evidence from applicant-specific evidence.

## Review Checks

- Each source is traceable.
- Each claim has an evidence source or is marked as a gap.
- Citation slots are planned before prose drafting.
- Weak or indirect support is labeled.
- No invented DOI, journal, author, citation count, or publication venue appears.
