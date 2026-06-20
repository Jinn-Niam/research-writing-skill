---
name: verification
description: Use when checking that NIW and research-writing outputs are complete, evidence-backed, and ready for delivery
---

# Verification

Verification turns completion claims into evidence. Do not say a task is complete until the required checks have run or the reason for not running them is recorded.

## Repository Checks

After changing skills or workflow documents, run:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/check_skill_integrity.ps1
```

Before delivering a manuscript workspace, run:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/research_quality_gate.ps1 -ProjectPath <paper-project>
```

## Manuscript Checks

- Required files exist.
- `plan/progress.md` contains a capability-use audit for medium tasks.
- Evidence-driven sections have an evidence map.
- Task packets exist under `plan/task-packets` where required.
- User requirements and process notes are not in body text.
- No fabricated citations, exhibit facts, or research results appear.
- Mock/synthetic data is labeled and not presented as real.

## NIW Checks

- Proposed endeavor is specific.
- Field importance is evidence-supported.
- Applicant-specific impact is separated from general field importance.
- Future plans are not described as completed achievements.
- Legal conclusions are not asserted without user-provided approved language.
