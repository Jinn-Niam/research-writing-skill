# Literature Review Module

Build traceable literature maps, evidence claim tables, and citation slot plans.

## Relationship to Skills

The authoritative workflow lives under `skills/`. This module remains for legacy compatibility and should stay conceptually aligned with the matching skill file.

## NIW-Oriented Rules

- Use polished English.
- Tie material claims to evidence.
- Separate field importance from applicant-specific impact.
- Distinguish proven achievements from future plans.
- Keep user instructions and process notes out of manuscript text.
- Do not fabricate citations, metrics, legal conclusions, or petition facts.

## Recommended Workflow

1. Start with `skills/using-research-writing/SKILL.md`.
2. Route medium or full-document work through `skills/paper-orchestration/SKILL.md`.
3. Create or update `plan/` files.
4. Build an evidence map before evidence-driven drafting.
5. Draft one section at a time.
6. Review and record verification before delivery.

## Evidence Claim Mapping

Use an evidence claim table with citation slot planning before drafting. Run search commands such as:

```bash
python3 scripts/scholar_search.py "national interest waiver research impact" --format json
python3 scripts/scholar_search.py "transformer attention" --format bibtex --output refs.bib
```
