# Tasks: Personal AI Employee (Bronze Tier)

**Input**: Design documents from `specs/001-personal-ai-employee/`
**Prerequisites**: `plan.md`, `spec.md`

## Phase 1: Repository Initialization (P1)
- [ ] TASK-001 [P1] Initialize repo: create .gitignore, setup basic README.md, requirements.txt, pyproject.toml (Python 3.13)
- [ ] TASK-002 [P1] Configure linting (flake8/black) and type-checking (mypy)

## Phase 2: Obsidian Vault (P2)
- [ ] TASK-003 [P1] Create bash/ps1 script to initialize `Inbox/`, `Needs_Action/`, `Done/`, `Skills/`, `Logs/`
- [ ] TASK-004 [P1] Verify Obsidian Vault directory structure

## Phase 3: Folder Structure (P2)
- [ ] TASK-005 [P1] Generate `Dashboard.md` (initial structure)
- [ ] TASK-006 [P1] Generate `Company_Handbook.md` (initial rules)

## Phase 4: Dashboard (P3)
- [ ] TASK-007 [P2] Implement `src/vault/dashboard_generator.py`
- [ ] TASK-008 [P2] Integrate dashboard generator into orchestrator loop

## Phase 5: Company Handbook (P3)
- [ ] TASK-009 [P2] Draft content for `Company_Handbook.md` including constraints for Claude

## Phase 6: Agent Skills (P4)
- [ ] TASK-010 [P2] Create base `src/skills/base.py` for skill abstraction
- [ ] TASK-011 [P2] Implement sample skill `src/skills/file_organizer.py`

## Phase 7: File Watcher (P4)
- [ ] TASK-012 [P2] Implement `src/watchers/file_watcher.py` (using `watchdog` library)

## Phase 8: Claude Integration (P5)
- [ ] TASK-013 [P3] Implement `src/orchestrator/task_loop.py`
- [ ] TASK-014 [P3] Wire watcher events to orchestrator task processing

## Phase 9: Logging (P5)
- [ ] TASK-015 [P3] Implement logging module `src/vault/logger.py` to `Logs/` directory

## Phase 10: Testing (P5)
- [ ] TASK-016 [P3] Write E2E integration test for Task added -> Processed -> Done
