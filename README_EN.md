# NIW Research Writing Assistant

> English documentation for an evidence-driven writing skill that helps prepare National Interest Waiver (NIW) research statements, petition narratives, exhibit-driven briefs, recommendation-letter drafts, and related academic materials.

This repository upgrades NIW paper preparation from one-off chat into a trackable, recoverable, and reusable workflow. It is designed for researchers, engineers, physicians, scholars, founders, and other professionals who need to explain their work in polished English while keeping every claim tied to evidence.

## What This Is

This is not a generic polishing prompt pack. It is a multi-platform skill system for NIW-style research and petition writing. Before drafting, it aligns the proposed endeavor, field, evidence base, audience, document type, target structure, and risk boundaries. It then routes work to specialized skills for brainstorming, evidence mapping, chapter writing, literature review, figures, peer review, and LaTeX output.

The workflow is especially useful when a document must connect technical achievements to U.S. national importance, practical impact, future work, and independent evidence. It supports NIW petition narratives, proposed-endeavor statements, research summaries, recommendation support materials, exhibit descriptions, academic manuscripts, and supporting technical papers.

## Core Capabilities

- **Brainstorming**: conversational scoping of endeavor, discipline, contribution, evidence, audience, and document structure.
- **Evidence-driven writing**: claim-evidence maps before drafting Introduction, Background, Related Work, or NIW merit sections.
- **NIW narrative support**: converts achievements into clear English arguments about field value, implementation potential, and evidentiary support.
- **Chapter and section drafting**: one section at a time, with review before moving on.
- **Literature and citation support**: traceable reference gathering and citation-slot planning; no fabricated sources.
- **Figure support**: reproducible Python charts and prompt-ready diagrams for methods, workflows, impact, and exhibit summaries.
- **LaTeX and Markdown output**: version-controlled deliverables that can later be moved into Word or PDF templates.
- **Quality gates**: capability-use audits, two-stage review, style checks, and manuscript quality verification.

## Supported Platforms

| Platform | Configuration |
|----------|---------------|
| Claude Code | `.claude-plugin/plugin.json` |
| Cursor | `.cursor-plugin/plugin.json` |
| Codex | `.codex/INSTALL.md` |
| OpenCode | `.opencode/INSTALL.md` |
| Gemini CLI | `GEMINI.md` |
| Other agents | `AGENTS.md` |

## Expected Outputs

| Output type | Default format | Purpose |
|---|---|---|
| NIW narrative sections | `.md` / plain text / `.tex` | Proposed endeavor, impact, qualifications, future plan |
| Research-paper chapters | `chapters/*.md` | One chapter or section per file |
| Evidence maps | `refs/evidence-map.md` or `plan/evidence-map.md` | Claim-to-source traceability |
| Task packets | `plan/task-packets/*.md` | Auditable scope for medium and full-document work |
| Figure scripts | `.py` | Reproducible charts or exhibit visuals |
| LaTeX project | `chapters/*.tex` + `main.tex` | Compilable technical paper output |

## NIW Writing Boundaries

This repository helps organize and write evidence-based materials. It does not provide legal advice, make eligibility determinations, or replace immigration counsel. USCIS forms, legal arguments, final petition strategy, and attorney review remain outside this skill's scope unless the user provides explicit instructions and verified source material.

NIW writing must not exaggerate a record. The assistant should preserve limits, evidence gaps, dates, authorship roles, citation counts, implementation status, and the difference between demonstrated impact and planned future work. If a claim is only aspirational, label it as planned or proposed rather than established.

## Standard Workflow

1. **Entry routing**: start with `skills/using-research-writing/`.
2. **Orchestration**: medium or full-document work goes through `skills/paper-orchestration/`.
3. **Brainstorming**: clarify endeavor, field, audience, evidence, target document, and structure.
4. **Evidence mapping**: build `refs/evidence-map.md` or `plan/evidence-map.md` before evidence-driven sections.
5. **Section drafting**: write one section at a time in `chapters/` or another agreed path.
6. **Review**: use peer review, verification, and quality gates before delivery.
7. **Final formatting**: move Markdown or LaTeX into Word, PDF, or attorney-provided templates as needed.

## Quality Gates

Medium or full-document tasks must use `skills/paper-orchestration/`, persist task packets under `plan/task-packets/`, and record a capability-use audit in `plan/progress.md`. Introduction, Related Work, Background, and NIW merit sections require `refs/evidence-map.md` or `plan/evidence-map.md` before drafting. Experiment and results sections require `plan/experiment-protocol.md`, `tables/table-schema.md`, and `figures/data-manifest.md` when data is involved.

Common checks:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/check_skill_integrity.ps1
powershell -ExecutionPolicy Bypass -File scripts/research_quality_gate.ps1 -ProjectPath <paper-project>
```

## Skill Map

| Scenario | Skill |
|---|---|
| Entry and routing | `skills/using-research-writing/` |
| Medium/full-paper orchestration | `skills/paper-orchestration/` |
| Brainstorming | `skills/brainstorming-research/` |
| Evidence-driven NIW or research sections | `skills/evidence-driven-writing/` |
| Chapter writing | `skills/writing-chapters/` |
| Experiment and results planning | `skills/experiment-results-planning/` |
| LaTeX output | `skills/latex-output/` |
| General writing standards | `skills/writing-core/` |
| Humanities and policy writing | `skills/writing-humanities/` |
| Medical and life-science writing | `skills/writing-medical/` |
| Legal and policy-adjacent writing | `skills/writing-law/` |
| Literature review | `skills/literature-review/` |
| Translation, polishing, and de-AI editing | `skills/prompts-collection/` |
| Pre-submission review | `skills/peer-review/` |
| Statistical analysis | `skills/statistical-analysis/` |
| Python figures | `skills/figures-python/` |
| Diagrams and visual prompts | `skills/figures-diagram/` |
| Environment setup | `skills/environment-setup/` |

## Installation

```bash
git clone https://github.com/Norman-bury/research-writing-skill.git
cd research-writing-skill
```

For Codex, see `.codex/INSTALL.md`. For OpenCode, see `.opencode/INSTALL.md`. For other platforms, place the repository in the NIW or paper project root and load the appropriate entry file.

## Delivering Markdown to Word

By default, the system writes version-controlled Markdown or LaTeX files rather than final `.docx` files. To produce Word-ready text, ask for a plain-text paragraph version, copy it into Word, and apply the attorney, institution, or journal template manually. Pandoc can also convert Markdown to Word:

```bash
pandoc draft.md --reference-doc=template.docx -o draft.docx
```

Always check heading levels, captions, cross-references, exhibits, citations, and final formatting after conversion.

## Repository Structure

```text
research-writing-skill/
├── SKILL.md
├── AGENTS.md
├── GEMINI.md
├── README.md
├── README_EN.md
├── skills/
├── modules/
├── plan-template/
├── templates/
├── latex-templates/
├── scripts/
└── hooks/
```

## Version

Version: 3.1.0

The current documentation is English-first and NIW-oriented while preserving the original research-writing workflow, skill names, and verification gates.
