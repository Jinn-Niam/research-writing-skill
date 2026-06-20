# NIW Research Writing Assistant

This repository contains a multi-platform skill set for English NIW evidence writing and research-paper preparation. When a user asks for an NIW statement, proposed endeavor narrative, research summary, technical paper, recommendation support draft, exhibit explanation, or related academic writing task, route through the skills below.

## Skill List

| Skill name | Path | Purpose |
|---|---|---|
| using-research-writing | `skills/using-research-writing/SKILL.md` | Entry skill, rule gate, and routing |
| paper-orchestration | `skills/paper-orchestration/SKILL.md` | Medium/full-document orchestration, task packets, capability-use audit |
| brainstorming-research | `skills/brainstorming-research/SKILL.md` | Conversational scoping of endeavor, paper type, field, evidence, and structure |
| evidence-driven-writing | `skills/evidence-driven-writing/SKILL.md` | Evidence maps for Introduction, Related Work, Background, and NIW merit sections |
| writing-chapters | `skills/writing-chapters/SKILL.md` | Section-by-section drafting and review |
| experiment-results-planning | `skills/experiment-results-planning/SKILL.md` | Experiment protocol, result tables, and mock/synthetic data boundaries |
| latex-output | `skills/latex-output/SKILL.md` | LaTeX project output |
| literature-review | `skills/literature-review/SKILL.md` | Literature search, evidence synthesis, citation planning |
| figures-python | `skills/figures-python/SKILL.md` | Reproducible data figures |
| peer-review | `skills/peer-review/SKILL.md` | Quality and submission-risk review |

## Usage

1. Start with `using-research-writing` for every NIW or research writing task.
2. For medium or full-document work, route first to `paper-orchestration`.
3. Complete brainstorming before drafting.
4. Build evidence maps before evidence-driven sections.
5. Draft one section at a time and record verification in `plan/progress.md`.

## Core Rules

- Complete brainstorming before writing.
- Medium tasks require a task packet, two-stage review, and capability-use audit.
- Introduction, Related Work, Background, and NIW merit sections require an evidence map.
- Run `scripts/check_skill_integrity.ps1` after skill changes.
- Run `scripts/research_quality_gate.ps1 -ProjectPath <paper-project>` before manuscript delivery.
- Maintain `plan/` as persistent project memory.
- Ask for confirmation after each chapter or major section.
- Never fabricate citations, evidence, petition facts, or research results.
