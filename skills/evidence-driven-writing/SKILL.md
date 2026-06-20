---
name: evidence-driven-writing
description: Use when writing or revising NIW merit sections, Introduction, Related Work, background, literature synthesis, or any section where references must drive claims
---

# Evidence-Driven Writing

This skill turns a literature and exhibit pool into a traceable argument. It is required for NIW national-interest rationale, proposed-endeavor support, Introduction, Related Work, Background, and any cited section.

## Hard Gate

Do not write the section until an evidence map and paragraph blueprint exist.

Required artifacts:

- `refs/evidence-map.md` or `plan/evidence-map.md`
- `plan/chapter-blueprints/<section>-blueprint.md`
- `plan/review/evidence-coverage.md`

## Evidence Map

Create one row per usable source or exhibit:

| Source ID | Citation or exhibit | Source type | Verified fact | Supported claim | Citation slot | NIW relevance | Risk |
|---|---|---|---|---|---|---|---|

Rules:

- Use the user's evidence first.
- Use only information from title, abstract, DOI metadata, public records, user-provided notes, or available full text.
- One citation or exhibit supports one concrete claim.
- Mark weak, indirect, dated, or self-authored evidence as risk.
- Separate established impact from proposed future benefit.

## Paragraph Blueprint

For each paragraph, define:

```markdown
### Paragraph N
- Role: context / field importance / evidence synthesis / limitation / proposed endeavor / contribution / future plan
- Main claim:
- Evidence IDs:
- Citation slot:
- Contrast or transition:
- Forbidden content:
```

Only after the blueprint is complete may manuscript prose be written.

## NIW Argument Pattern

A strong NIW-facing evidence section usually follows this chain:

1. Define the field problem and why it matters.
2. Explain the specific proposed endeavor or research contribution.
3. Connect the contribution to evidence: publications, citations, implementation, patents, standards, awards, grants, clinical use, industry adoption, or independent expert views.
4. State the public or field-level benefit without overstating legal conclusions.
5. Separate demonstrated achievements from future plans.

## Research Introduction Pattern

A publishable technical Introduction usually follows this chain:

1. Application context and why the problem matters.
2. Existing technical routes grouped by method family.
3. Bottleneck cascade: what each route solves and what remains unresolved.
4. Specific research gap the proposed method can address.
5. Contributions written as prose or a short target-compliant list.

## Related Work Pattern

Organize by theme, not by chronological paper dump:

- Theme opening.
- Evidence synthesis across 2-4 sources.
- Critical boundary.
- Bridge to the proposed method or endeavor.

## Body Contamination Firewall

User requirements and process notes must not enter manuscript text. Phrases such as "write naturally", "avoid generic wording", "discussion prompt", "fill later", "user should replace", and "this section is a template" belong in plan files, never in chapters.

Compression is not deletion. When shortening, preserve the claim, evidence, method condition, and limitation.

## Anti-Enumeration Gate

Literature-driven and NIW evidence sections fail review if they read like source notes. Each paragraph must synthesize at least two of these elements: problem condition, method family, public benefit, limitation, citation-backed boundary, evidence of impact, or direct bridge to the proposed endeavor.

## GPR Sample

For a reusable example of literature-driven argument structure, read `references/gpr-introduction-example.md`. Use it as a pattern, not as content for unrelated papers.
