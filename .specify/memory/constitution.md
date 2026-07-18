<!--
SYNC IMPACT REPORT:
- Version change: Initial Template -> 1.0.0
- List of modified principles:
  - Created "I. Local First"
  - Created "II. Privacy First"
  - Created "III. Agent Skills First"
  - Created "IV. Human In The Loop"
  - Created "V. File-Driven Workflow"
  - Created "VI. Clean Architecture"
  - Created "VII. Simplicity First (Bronze Tier Limits)"
- Added sections:
  - "Technology Stack & Coding Standards"
  - "Development Workflow & Deliverables"
- Removed sections: None
- Templates requiring updates:
  - ✅ updated: None (All templates compatible with the new constitution)
- Follow-up TODOs: None
-->

# Personal AI Employee (Bronze Tier) Constitution

## Core Principles

### I. Local First
All project data MUST reside exclusively inside the local Obsidian Vault. External network/cloud dependencies are strictly prohibited, except for optional and configurable LLM APIs. The system MUST remain fully functional offline for all non-AI features.

### II. Privacy First
Under no circumstances may secrets, API keys, credentials, or sensitive configurations be stored inside the Obsidian Vault or committed to source control. All secrets MUST be injected strictly via system environment variables or local `.env` files (which MUST be git-ignored).

### III. Agent Skills First
Every AI capability and action MUST be implemented as a modular Agent Skill. Prompts MUST NOT contain hardcoded business logic or execution control flow. Prompts are configuration; the logical orchestration, parsing, and execution of decisions belong in structured, type-safe code.

### IV. Human In The Loop
To ensure user safety and trust, sensitive or state-mutating operations MUST require explicit human approval. The Bronze Tier architecture MUST define and prepare the approval architecture interfaces, data schemas, and state flags in the vault, even though automated external action integrations are not yet active in this tier.

### V. File-Driven Workflow
The orchestrator and agent MUST communicate exclusively via markdown files within a predefined Obsidian Vault layout.
The primary directory structure MUST include:
- `Inbox/`: For incoming tasks and requests.
- `Needs_Action/`: For tasks requiring human review or input.
- `Done/`: For successfully completed tasks and archived logs.
- `Skills/`: Containing markdown definitions and configuration files for available Agent Skills.
- `Logs/`: Chronological audit logs of system actions and agent interactions.
- `Dashboard.md`: The central hub for status, current focus, and system health.
- `Company_Handbook.md`: System-wide context, rules, and guidance for the AI employee.

### VI. Clean Architecture
The codebase MUST be structured into strict, unidirectional layers to guarantee separation of concerns and high maintainability:
1. **Watchers**: Listen for events and file changes in the vault.
2. **Orchestrator**: Parses input markdown, runs loop, and schedules skills.
3. **Agent Skills**: Executable tasks, tool calling, and prompt interactions.
4. **Vault**: Low-level data access, file CRUD, parsing, and metadata extraction.
5. **Documentation**: Specifications, plans, user guides, and architecture records.

No layer may bypass adjacent layers (e.g., Watchers must not access the Vault database directly without going through the Orchestrator/Vault API).

### VII. Simplicity First (Bronze Tier Limits)
To guarantee rapid deployment and rock-solid reliability, the Bronze Tier MUST avoid unnecessary integrations and scope creep.
- NO banking or financial APIs.
- NO Gmail or email clients.
- NO WhatsApp or messaging platforms.
- NO Odoo or enterprise integrations.
- NO MCP (Model Context Protocol) external action side-effects.
- The ONLY active watcher permitted is a local File Watcher monitoring the Obsidian Vault.

## Technology Stack & Coding Standards

### Stack Requirements
- **Python**: Version 3.13+ MUST be used for backend and orchestrator logic.
- **Node.js**: Version 24+ MUST be used for JS-based tools and frontend/watcher elements (if any).
- **Documentation**: All specifications, manuals, plans, and reports MUST be written in Markdown.

### Quality & Programming Standards
- **Type Hints**: Explicit, strict Python type hints are MANDATORY for all function signatures and variable declarations.
- **Style Compliance**: All Python code MUST conform to PEP8 guidelines and pass local linters.
- **SOLID Principles**: Object-oriented designs MUST adhere strictly to SOLID principles, favoring composition over inheritance.
- **DRY & KISS**: Avoid premature optimization and code duplication. Keep implementations direct and simple.

## Development Workflow & Deliverables

### Development Lifecycle
Development MUST follow the Spec-Driven Development (SDD) process:
1. Feature Specification (`spec.md`) with prioritized and testable user stories.
2. Implementation Plan (`plan.md`) describing the technical approach, data model, and API contracts.
3. Task List (`tasks.md`) detailing the exact, testable steps grouped by user story.
4. Red-Green-Refactor implementation.
5. Prompt History Records (PHRs) created for every interaction to maintain compliance.

### Deliverables Check
To be considered complete, every feature/version delivery MUST provide:
- A fully working local MVP satisfying the specification.
- Readable, comprehensive markdown documentation.
- A clean, simple architecture that establishes the foundation for easy future upgrade to the Silver Tier.

## Governance
This Constitution is the supreme authority governing the Personal AI Employee project. Every architectural decision, implementation plan, and pull request MUST verify compliance against these principles. Any complexity introduced MUST be explicitly justified. All amendments to this Constitution require updating the version number, ratification date, and a detailed Sync Impact Report prepended to this file.

**Version**: 1.0.0 | **Ratified**: 2026-07-18 | **Last Amended**: 2026-07-18
