# Implementation Plan: Personal AI Employee (Silver Tier)

**Branch**: `002-silver-tier-expansion` | **Date**: 2026-07-24 | **Spec**: [specs/002-personal-ai-employee-silver/spec.md](specs/002-personal-ai-employee-silver/spec.md)
**Input**: Silver Tier feature specification

## Summary
Extend the Bronze Tier by adding external watcher capabilities (Gmail, WhatsApp), a planning engine, human-in-the-loop approval workflows, and external action integrations (Email MCP, LinkedIn draft generation), all while preserving the local-first, vault-driven architecture.

## Technical Context
**Language/Version**: Python 3.14+ (Upgrade required), Node.js 24+  
**Infrastructure**: Local vault (Obsidian), environment variables for secrets, MCP server integration.  
**Testing**: Expanded test suite covering external watchers and approval workflows.  
**Constraints**: No regression to Bronze functionality. All new external interactions must be logged and approved.

## Implementation Phases

### Phase 1: Vault Structure Extension
- **Objectives**: Create folders for Silver workflow.
- **Files**: `vault/Plans/`, `vault/Pending_Approval/`, `vault/Approved/`, `vault/Rejected/`, `vault/Drafts/`.
- **Dependencies**: None.
- **Acceptance Criteria**: Folder structure created successfully.

### Phase 2: Gmail Watcher
- **Objectives**: Monitor inbox for "important" unread emails.
- **Files**: `app/watchers/gmail_watcher.py`.
- **Dependencies**: Google Gmail API access (via environment secrets).
- **Acceptance Criteria**: Unread important email triggers file creation in `vault/Needs_Action`.

### Phase 3: WhatsApp Watcher
- **Objectives**: Monitor "urgent" messages.
- **Files**: `app/watchers/whatsapp_watcher.py`.
- **Dependencies**: WhatsApp API access (via environment secrets).
- **Acceptance Criteria**: Urgent message triggers file creation in `vault/Needs_Action`.

### Phase 4: Planning Skill
- **Objectives**: Aggregate `Needs_Action` into `Plans/*.md`.
- **Files**: `app/skills/planning_skill.py`.
- **Dependencies**: `app/vault/` utilities.
- **Acceptance Criteria**: Task files successfully aggregated into structured plan files.

### Phase 5: Email MCP Interface
- **Objectives**: Implement MCP tool for sending email.
- **Files**: `app/skills/email_mcp_skill.py`.
- **Dependencies**: MCP protocol libraries.
- **Acceptance Criteria**: Email only sent if task is present in `vault/Approved`.

### Phase 6: Approval Workflow
- **Objectives**: Implement state management logic for tasks.
- **Files**: `app/orchestrator/approval_logic.py`.
- **Dependencies**: File system watcher.
- **Acceptance Criteria**: Task moves between folders result in correct state transitions.

### Phase 7: LinkedIn Draft Skill
- **Objectives**: Generate business post draft.
- **Files**: `app/skills/linkedin_draft_skill.py`.
- **Dependencies**: LLM API.
- **Acceptance Criteria**: Generated draft saved as markdown file in `vault/Drafts`.

### Phase 8: Scheduler
- **Objectives**: Run watchers on a schedule.
- **Files**: `app/scheduler/scheduler.py`.
- **Dependencies**: Watchers.
- **Acceptance Criteria**: Watchers execute periodically without manual intervention.

### Phase 9: Testing
- **Objectives**: Full integration and regression testing.
- **Files**: `app/tests/test_silver_tier.py`.
- **Dependencies**: All Silver Tier modules.
- **Acceptance Criteria**: All unit and integration tests pass. No Bronze regression.

### Phase 10: Documentation
- **Objectives**: Finalize handbook and user guides.
- **Files**: `Company_Handbook.md`, `specs/002-personal-ai-employee-silver/README.md`.
- **Dependencies**: None.
- **Acceptance Criteria**: Documentation reflects new Silver Tier workflows.
