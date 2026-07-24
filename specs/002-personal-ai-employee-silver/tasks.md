# Task List: Personal AI Employee (Silver Tier)

**Branch**: `002-silver-tier-expansion` | **Date**: 2026-07-24 | **Plan**: [specs/002-personal-ai-employee-silver/plan.md](specs/002-personal-ai-employee-silver/plan.md)

## Phase 1: Vault Structure Extension
- **ST-001**: Create Silver Tier folder structure (`vault/Plans/`, `vault/Pending_Approval/`, `vault/Approved/`, `vault/Rejected/`, `vault/Drafts/`).
    - **Dependencies**: None.
    - **Files to modify**: None (New files only).
    - **Acceptance criteria**: All folders exist.

## Phase 2: Gmail Watcher
- **ST-002**: Implement `app/watchers/gmail_watcher.py`.
    - **Dependencies**: ST-001.
    - **Files to modify**: `app/watchers/gmail_watcher.py`.
    - **Acceptance criteria**: Unread important emails trigger markdown task creation in `vault/Needs_Action`.

## Phase 3: WhatsApp Watcher
- **ST-003**: Implement `app/watchers/whatsapp_watcher.py`.
    - **Dependencies**: ST-001.
    - **Files to modify**: `app/watchers/whatsapp_watcher.py`.
    - **Acceptance criteria**: Urgent messages trigger markdown task creation in `vault/Needs_Action`.

## Phase 4: Planning Skill
- **ST-004**: Implement `app/skills/planning_skill.py`.
    - **Dependencies**: ST-001.
    - **Files to modify**: `app/skills/planning_skill.py`.
    - **Acceptance criteria**: Tasks in `vault/Needs_Action` successfully aggregated to `vault/Plans/`.

## Phase 5: Email MCP Interface
- **ST-005**: Implement Email MCP Skill (`app/skills/email_mcp_skill.py`).
    - **Dependencies**: ST-001, ST-008.
    - **Files to modify**: `app/skills/email_mcp_skill.py`.
    - **Acceptance criteria**: Emails sent ONLY if task in `vault/Approved/`.

## Phase 6: Approval Workflow
- **ST-006**: Implement approval state management (`app/orchestrator/approval_logic.py`).
    - **Dependencies**: ST-001.
    - **Files to modify**: `app/orchestrator/approval_logic.py`.
    - **Acceptance criteria**: Movement between `Needs_Action`, `Pending_Approval`, `Approved`, `Rejected` is functional.

## Phase 7: LinkedIn Draft Skill
- **ST-007**: Implement `app/skills/linkedin_draft_skill.py`.
    - **Dependencies**: ST-001.
    - **Files to modify**: `app/skills/linkedin_draft_skill.py`.
    - **Acceptance criteria**: Generated drafts saved to `vault/Drafts/`.

## Phase 8: Scheduler
- **ST-008**: Implement periodic scheduler (`app/scheduler/scheduler.py`).
    - **Dependencies**: ST-002, ST-003.
    - **Files to modify**: `app/scheduler/scheduler.py`.
    - **Acceptance criteria**: Watchers run periodically.

## Phase 9: Testing
- **ST-009**: Implement integration tests (`app/tests/test_silver_tier.py`).
    - **Dependencies**: ST-002 through ST-008.
    - **Files to modify**: `app/tests/test_silver_tier.py`.
    - **Acceptance criteria**: All Silver Tier tests pass, no Bronze Tier regressions.

## Phase 10: Documentation
- **ST-010**: Update `Company_Handbook.md` and create `specs/002-personal-ai-employee-silver/README.md`.
    - **Dependencies**: All previous tasks.
    - **Files to modify**: `Company_Handbook.md`, `specs/002-personal-ai-employee-silver/README.md`.
    - **Acceptance criteria**: Documentation covers Silver Tier workflow.
