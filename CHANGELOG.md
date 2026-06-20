# Changelog

## [3.1.0] - 2026-05-10

### Changed

- Reframed the documentation as English-first NIW and research writing support.
- Preserved the modular skill architecture, platform entry points, and verification gates.
- Kept the orchestration requirement for medium and full-document tasks.
- Clarified that NIW writing must be evidence-driven and must not fabricate petition facts, citations, or legal conclusions.

### Added

- Stronger references to `paper-orchestration`, task packets, evidence maps, and capability-use audits.
- NIW-friendly examples for proposed endeavor statements, impact narratives, exhibit summaries, recommendation support materials, and technical papers.
- Clearer boundaries between demonstrated achievements, proposed future work, and planning placeholders.

### Verification

Run after workflow edits:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/check_skill_integrity.ps1
```

Run before manuscript delivery:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/research_quality_gate.ps1 -ProjectPath <paper-project>
```
