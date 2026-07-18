# Implementation Plan: Personal AI Employee (Bronze Tier)

**Branch**: `001-personal-ai-employee` | **Date**: 2026-07-18 | **Spec**: [specs/001-personal-ai-employee/spec.md](specs/001-personal-ai-employee/spec.md)
**Input**: Feature specification from `specs/001-personal-ai-employee/spec.md`

## Summary
Build a Local-First AI Employee utilizing an Obsidian Vault as the interaction layer. Claude Code orchestrates task execution through file watchers, while Agent Skills encapsulate logic. The system is constrained to Bronze Tier simplicity (no external API integrations except LLMs).

## Technical Context
**Language/Version**: Python 3.13, Node.js 24  
**Primary Dependencies**: Obsidian (Vault access), Claude Code (agent), File Watcher  
**Storage**: Local Obsidian Vault files  
**Testing**: `pytest` for Python logic, basic shell integration tests  
**Target Platform**: Local Machine (macOS/Windows/Linux)  
**Project Type**: Single local project  
**Performance Goals**: < 3s end-to-end task processing  
**Constraints**: Fully offline (excluding LLM API), no secrets in vault  
**Scale/Scope**: Single user, single vault

## Constitution Check
*Compliance verified.*
- Local-First: Data in vault only.
- Privacy-First: No secrets in vault.
- Agent Skills: Decoupled logic.
- Human In The Loop: Approval architecture defined.
- File-Driven: Standardized folder layout.
- Clean Architecture: Unidirectional layers.
- Simplicity: No forbidden integrations.

## Project Structure

### Source Code
```text
src/
├── watchers/       # File system monitoring
├── orchestrator/   # Task loop and skill scheduling
├── skills/         # Executable Agent Skills
├── vault/          # File parsing and metadata logic
└── cli/            # Entry point for human interaction
```

---

## Implementation Phases

### Phase 1: Repository Initialization
- **Objectives**: Initialize repo structure, commit constitution, spec, plan.
- **Deliverables**: Verified folder structure.
- **Est. Time**: 1 hour.
- **Risks**: Git configuration issues.
- **Validation**: Repo structure matches constraints.

### Phase 2: Obsidian Vault
- **Objectives**: Define standard folder layout (`Inbox/`, `Needs_Action/`, etc.).
- **Deliverables**: Validated folder structure script.
- **Est. Time**: 1 hour.
- **Risks**: Folder naming inconsistencies.
- **Validation**: Script creates all mandatory folders.

### Phase 3: Folder Structure
- **Objectives**: Set up core markdown placeholders.
- **Deliverables**: `Dashboard.md`, `Company_Handbook.md`.
- **Est. Time**: 1 hour.
- **Risks**: Template drift.
- **Validation**: Files created with correct initial content.

### Phase 4: Dashboard
- **Objectives**: Implement dashboard generation logic.
- **Deliverables**: `Dashboard.md` auto-update script.
- **Est. Time**: 2 hours.
- **Risks**: Parsing errors in existing markdown.
- **Validation**: Dashboard reflects vault state correctly.

### Phase 5: Company Handbook
- **Objectives**: Create the master AI guidance document.
- **Deliverables**: `Company_Handbook.md` content.
- **Est. Time**: 1 hour.
- **Risks**: Vague instructions.
- **Validation**: Rules are clear and actionable by LLM.

### Phase 6: Agent Skills
- **Objectives**: Implement skill loading framework.
- **Deliverables**: `src/skills/` base classes and directory structure.
- **Est. Time**: 3 hours.
- **Risks**: Logic leaking into prompts.
- **Validation**: Skill modules are independently loadable and testable.

### Phase 7: File Watcher
- **Objectives**: Implement robust vault monitoring.
- **Deliverables**: `src/watchers/` logic.
- **Est. Time**: 3 hours.
- **Risks**: High CPU usage, file lock issues.
- **Validation**: Changes detected within < 1s.

### Phase 8: Claude Integration
- **Objectives**: Connect file events to Claude/orchestrator.
- **Deliverables**: Integration between watcher and skills.
- **Est. Time**: 4 hours.
- **Risks**: Infinite loops, uncontrolled costs.
- **Validation**: Tasks triggered by file changes.

### Phase 9: Logging
- **Objectives**: Implement chronological audit trail.
- **Deliverables**: `Logs/` directory and log entry logic.
- **Est. Time**: 2 hours.
- **Risks**: Log growth size.
- **Validation**: Actionable audit trail exists for every event.

### Phase 10: Testing
- **Objectives**: Verify E2E task workflow.
- **Deliverables**: Integration test suite.
- **Est. Time**: 3 hours.
- **Risks**: Non-deterministic agent behavior.
- **Validation**: 100% pass on core E2E scenarios.

---
**Structure Decision**: Single project structure with source code in `src/`.
