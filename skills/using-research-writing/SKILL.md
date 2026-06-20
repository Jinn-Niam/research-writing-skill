---
name: using-research-writing
description: Use when starting any NIW or research writing task - establishes workflow and routes to appropriate skills
---

<SUBAGENT-STOP>
If you are a subagent assigned a specific packet, skip this entry skill and follow the packet.
</SUBAGENT-STOP>

<EXTREMELY-IMPORTANT>
When the user asks for NIW materials, research writing, proposed endeavor statements, evidence summaries, literature review, technical papers, recommendation support, or manuscript revision, load the relevant skill before drafting.

If there is even a small chance that a skill applies, inspect it. Do not bypass the workflow and do not draft unsupported text.
</EXTREMELY-IMPORTANT>

## Instruction Priority

1. Explicit user instructions and repository-level agent instructions.
2. This NIW research writing skill system.
3. Default assistant behavior.

If the user asks to move quickly, simplify the discussion but still record the plan and evidence boundaries.

## Core Rules

- Call relevant skills before action.
- Medium or full-document work must use `paper-orchestration` first.
- Medium work includes more than one paragraph, more than one subsection, any chapter, evidence-chain revision, experiment/figure design, or quality rework.
- `paper-orchestration` manages stage detection, `plan/task-packets`, subagent routing, two-stage review, and capability-use audit.
- Drafting requires completed brainstorming and, for evidence-driven sections, an evidence map.

```dot
digraph skill_flow {
    "user message" [shape=doublecircle];
    "NIW or research writing?" [shape=diamond];
    "medium or full document?" [shape=diamond];
    "call paper-orchestration" [shape=box];
    "brainstorming complete?" [shape=diamond];
    "call brainstorming-research" [shape=box];
    "call task skill" [shape=box];
    "execute task" [shape=box];
    "update plan/progress.md" [shape=box];
    "ask user confirmation" [shape=doublecircle];

    "user message" -> "NIW or research writing?";
    "NIW or research writing?" -> "medium or full document?" [label="yes"];
    "NIW or research writing?" -> "execute task" [label="no"];
    "medium or full document?" -> "call paper-orchestration" [label="yes"];
    "medium or full document?" -> "brainstorming complete?" [label="no"];
    "call paper-orchestration" -> "brainstorming complete?";
    "brainstorming complete?" -> "call task skill" [label="yes"];
    "brainstorming complete?" -> "call brainstorming-research" [label="no"];
    "call brainstorming-research" -> "call task skill";
    "call task skill" -> "execute task";
    "execute task" -> "update plan/progress.md";
    "update plan/progress.md" -> "ask user confirmation";
}
```

## Red Flags

| AI thought | Correct action |
|---|---|
| "The user explained enough; start writing." | Complete brainstorming first. |
| "This is a small edit." | Check `plan/` and record the task. |
| "A proposed endeavor can be persuasive without evidence." | Build claim-evidence mapping. |
| "I can add citations later." | Never fabricate; plan citation slots first. |
| "The user is in a hurry." | Accelerate, but do not skip critical gates. |
| "The section is simple; no confirmation needed." | Ask for confirmation after each section/chapter. |
| "I remember the skill." | Re-read the current skill file. |

## Skill Routing

| Task type | Required skill |
|---|---|
| Medium task / full document / multi-section NIW package / quality rework | paper-orchestration |
| New NIW paper / proposed endeavor / topic scoping / first conversation | brainstorming-research |
| Introduction / Related Work / Background / NIW national-interest rationale / literature-driven paragraph | evidence-driven-writing + literature-review |
| One section or chapter | writing-chapters |
| Literature review | literature-review |
| Experiment design / results / mock or synthetic data / table plan | experiment-results-planning |
| Data visualization | figures-python |
| Workflow, architecture, or impact diagram | figures-diagram |
| Self-review / submission readiness | peer-review |
| Statistics | statistical-analysis |
| LaTeX output | latex-output |
| Environment setup | environment-setup |
| Translation, polishing, or de-AI editing | prompts-collection |

## Completion Rule

For medium and larger tasks, completion requires a capability-use audit in `plan/progress.md` that lists required skills, actual skills used, inputs consumed, unused inputs and why, artifacts, validation commands, and remaining risks.
