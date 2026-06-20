---
name: research-writing-assistant
description: Use when writing NIW evidence papers, proposed endeavor narratives, academic papers, theses, or research articles - supports brainstorming, evidence mapping, chapter writing, literature review, and LaTeX output
allowed-tools: Read Write Edit Bash WebSearch
---

# NIW Research Writing Assistant

An execution-oriented skill for English NIW evidence writing and research-paper preparation.

## Principles

- **Workflow before drafting**: brainstorm, confirm structure, then write.
- **Evidence before assertion**: every material claim must be traceable.
- **Precision before embellishment**: preserve scope, dates, roles, limitations, and evidence gaps.
- **Confirmation before continuation**: one section or chapter at a time.

## Architecture

| Platform | Configuration |
|---|---|
| Claude Code | `.claude-plugin/plugin.json` |
| Cursor | `.cursor-plugin/plugin.json` |
| Codex | `.codex/INSTALL.md` |
| OpenCode | `.opencode/INSTALL.md` |
| Gemini CLI | `GEMINI.md` |

## Skill List

### Core workflow skills

| Skill | Path | Purpose |
|---|---|---|
| using-research-writing | `skills/using-research-writing/` | Entry skill, rules, and routing |
| paper-orchestration | `skills/paper-orchestration/` | Medium/full-document orchestration |
| brainstorming-research | `skills/brainstorming-research/` | Conversational scoping before writing |
| writing-chapters | `skills/writing-chapters/` | Section and chapter drafting |
| latex-output | `skills/latex-output/` | LaTeX output |

### Writing support skills

| Skill | Path | Purpose |
|---|---|---|
| writing-core | `skills/writing-core/` | Core English writing standards |
| writing-humanities | `skills/writing-humanities/` | Humanities, policy, and social impact writing |
| writing-medical | `skills/writing-medical/` | Medical and life-science writing |
| writing-law | `skills/writing-law/` | Legal and policy-adjacent writing |
| literature-review | `skills/literature-review/` | Literature review and evidence synthesis |
| evidence-driven-writing | `skills/evidence-driven-writing/` | Evidence-driven Introduction, Background, and NIW merit sections |
| experiment-results-planning | `skills/experiment-results-planning/` | Experiments, results, and mock/synthetic data boundaries |

### Tool skills

| Skill | Path | Purpose |
|---|---|---|
| verification | `skills/verification/` | Evidence-based completion checks |
| figures-python | `skills/figures-python/` | Python data figures |
| figures-diagram | `skills/figures-diagram/` | Diagrams and visual prompts |
| peer-review | `skills/peer-review/` | Self-review and risk review |
| statistical-analysis | `skills/statistical-analysis/` | Statistical analysis support |
| prompts-collection | `skills/prompts-collection/` | Prompt templates for polishing and translation |
| environment-setup | `skills/environment-setup/` | Environment setup and troubleshooting |

## Red Flags

| AI assumption | Correct action |
|---|---|
| "The user was clear, so I can draft immediately." | Complete `brainstorming-research` first. |
| "This is only a small edit." | Check or create `plan/` and record the work. |
| "A plausible citation is enough." | Use only traceable sources. |
| "NIW impact can be generalized." | Tie impact to exhibits, publications, adoption, citations, funding, or user-provided facts. |
| "The section looks complete." | Run the required verification checks. |
| "User instructions can stay in the body." | Keep user requirements and process notes out of manuscript text. |

<EXTREMELY-IMPORTANT>
For any NIW or research writing task, start by loading `skills/using-research-writing/` and follow its routing. Do not skip brainstorming or evidence mapping when they are required.
</EXTREMELY-IMPORTANT>

## Standard Flow

1. Entry routing through `using-research-writing`.
2. Medium/full-document orchestration through `paper-orchestration`.
3. Brainstorming through `brainstorming-research`.
4. Evidence mapping through `evidence-driven-writing` and `literature-review` where claims require references.
5. Section drafting through `writing-chapters`.
6. Optional LaTeX, figures, statistics, or environment skills as needed.
7. Two-stage review and capability-use audit before completion.

## Output Standards

- Use polished English suitable for NIW petition materials or academic papers.
- Prefer coherent paragraphs over bullet-heavy body text.
- Avoid mechanical transitions and empty emphasis phrases.
- Preserve factual boundaries and citation traceability.
- Do not treat attorney instructions, user notes, or process scaffolding as manuscript content.

## Compatibility

The legacy `modules/` directory remains available for platforms that load Markdown modules directly. Keep it conceptually aligned with the authoritative `skills/` behavior.

## Version

- Version: 3.1.0
- Updated: 2026-05-10
- Maintenance target: executable, traceable, workflow-based, multi-platform NIW and research writing support.
