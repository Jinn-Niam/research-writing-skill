---
name: brainstorming-research
description: Use before writing any NIW or research paper - clarifies document type, proposed endeavor, field, evidence, methodology, and section structure through natural dialogue
---

# NIW and Research Writing Brainstorming

Help the user turn an NIW or research-writing idea into a complete writing plan through natural conversation.

**Core principle: ask one question at a time and wait for the user's answer before continuing.**

**Interaction principle: offer a recommended path and ask the user to confirm or adjust it.**

<EXTREMELY-IMPORTANT>
Do not present a long intake form. Use conversational questions, confirm understanding after each answer, and move step by step.
</EXTREMELY-IMPORTANT>

<HARD-GATE>
Before all brainstorming questions are answered and the user gives final confirmation, do not write manuscript text, create `chapters/`, call `writing-chapters`, or output actual section content.
</HARD-GATE>

## Default Language

For NIW materials, use polished English by default. For journal or academic papers, use English unless the user or target venue requires another language. Do not ask about language unless the context is ambiguous.

## First Prompt

Before formal questions, ask whether the user already has materials:

> Before we start, do you already have materials for this NIW or research document, such as a CV, publication list, citation report, proposed endeavor draft, recommendation letters, attorney outline, abstract, or target journal template? If yes, send them now and I will use them to plan the structure. If not, we can start from scratch.

Wait for the reply. If materials are provided, extract key facts and confirm them in later questions.

## Checklist

Complete these steps in order:

1. Explore project context: existing `plan/`, files, and user-provided materials.
2. Confirm document type: NIW proposed endeavor, personal statement, recommendation support, research paper, technical appendix, journal paper, thesis, or other.
3. Confirm field and audience.
4. Confirm proposed endeavor or paper title.
5. Confirm background, problem, and purpose.
6. Confirm methods, achievements, evidence, and future plan.
7. Detect LaTeX template if relevant.
8. Recommend a section structure based on document type and ask for confirmation.
9. Summarize all decisions and obtain explicit user confirmation.
10. Create `plan/` and `chapters/` only after confirmation.
11. Ask which section to draft first.

## Conversation Guide

### Question 1: Document Type

Ask naturally:

> What kind of document are we preparing: an NIW proposed endeavor statement, a research summary, a technical paper, recommendation-letter support, an exhibit explanation, or a journal/conference manuscript? If this is part of an attorney-led package, tell me the requested format.

Confirm the answer and explain the likely structure briefly.

### Question 2: Field and Audience

> What field does this work belong to, and who is the main reader: USCIS, an attorney, an evaluator, a recommender, journal reviewers, or a mixed audience?

### Question 3: Proposed Endeavor or Title

> What is the working title or proposed endeavor? A rough version is fine; I can help narrow it later.

### Question 4: Background and Purpose

> What problem does the work address, and why does that problem matter beyond your immediate employer or institution?

If the answer is broad, ask for the specific population, industry, scientific field, public benefit, or technology area affected.

### Question 5: Methods, Record, and Evidence

Ask for discipline-specific evidence:

- Engineering or computer science: systems, algorithms, deployments, benchmarks, patents, software, standards, citations, or adoption.
- Medicine or life science: disease area, cohort, clinical relevance, protocols, ethics status, publications, citations, or translational pathway.
- Social science or policy: population, data, policy relevance, measurable outcomes, reports, citations, or institutional use.
- Law or regulation: legal issue, cases, statutes, comparative method, policy impact, and source authority.

### LaTeX Template Detection

If `latex-templates/` contains template files, ask whether the user wants LaTeX output. Otherwise default to Markdown.

### Structure Confirmation

Recommend a structure rather than asking the user to design one from scratch:

> Based on your document type, I recommend this structure: [section list]. It covers the endeavor, field importance, evidence of impact, future plan, and conclusion. Should we use this, or do you want to adjust any section?

### Final Confirmation

Summarize:

- Document type
- Field and audience
- Proposed endeavor or title
- Background and purpose
- Evidence and achievements
- Future plan
- Output format
- Section structure

Then ask:

> Is this correct? After you confirm, I will create the project structure and we can begin drafting.

<HARD-GATE>
Wait for explicit confirmation such as "yes", "confirmed", "looks good", or equivalent. Do not assume consent.
</HARD-GATE>

## Project Structure After Confirmation

Create:

- `plan/project-overview.md`
- `plan/outline.md`
- `plan/progress.md`
- `plan/notes.md`
- `plan/stage-gates.md`
- `chapters/`

Use the templates in `plan-template/` where available.
