<!--
SYNC IMPACT REPORT:
- Version change: 2.0.0 -> 3.0.0
- List of modified principles:
  - Added "X. Fault Tolerance"
  - Added "XI. Auditability"
- Added sections:
  - "Gold Tier Expansion"
  - "MCP Policy"
  - "Social Media Policy"
  - "Accounting Policy"
  - "CEO Briefing Policy"
  - "Autonomy Policy"
- Updated sections:
  - "Mission"
  - "Core Principles"
  - "Technology Stack & Coding Standards"
- Follow-up TODOs: None
-->

# Personal AI Employee Constitution

## Mission
Build a fully autonomous AI Employee that evolves from Bronze and Silver Tiers into a comprehensive business assistant capable of managing both personal and business operations, preserving all existing functionality.

## Core Principles

### I. Local First
All project data MUST reside exclusively inside the local Obsidian Vault. External network/cloud dependencies are strictly prohibited, except for optional and configurable LLM APIs. The system MUST remain fully functional offline for all non-AI features.

### II. Privacy First
Under no circumstances may secrets, API keys, credentials, or sensitive configurations be stored inside the Obsidian Vault or committed to source control. All secrets MUST be injected strictly via system environment variables or local `.env` files (which MUST be git-ignored).

### III. Agent Skills First
Every AI capability and action MUST be implemented as a modular Agent Skill. Prompts MUST NOT contain hardcoded business logic or execution control flow. Prompts are configuration; the logical orchestration, parsing, and execution of decisions belong in structured, type-safe code.

### IV. Human In The Loop
To ensure user safety and trust, sensitive or state-mutating operations MUST require explicit human approval. This applies specifically to payments, banking, invoices, email sending, and social posting unless explicitly marked safe.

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
- `Briefings/`: Auto-generated CEO briefings.

### VI. Clean Architecture
The codebase MUST be structured into strict, unidirectional layers. No layer may bypass adjacent layers.

### VII. Simplicity First (Bronze Tier Limits)
To guarantee rapid deployment and rock-solid reliability, the Bronze Tier MUST avoid unnecessary integrations and scope creep.

### VIII. No Regression
Existing Bronze and Silver Tier functionality must never regress.

### IX. Functional Decomposition
Every AI capability MUST be implemented as an Agent Skill. Watchers detect events only. Skills perform reasoning. MCP servers perform external actions. Modular architecture only. Security before automation.

### X. Fault Tolerance
Network failures must never crash the application. Retry strategies are mandatory.

### XI. Auditability
Every action performed by the AI must generate structured logs.

## Gold Tier Expansion

### Required Gold Modules
- Business Intelligence
- Accounting
- Odoo Integration
- Multiple MCP Servers
- Social Media Automation
- CEO Briefing Generator
- Business Audit Engine
- Subscription Analyzer
- Error Recovery
- Ralph Wiggum Autonomous Loop

### MCP Policy
Gold Tier shall support multiple plug-and-play MCP servers (Filesystem, Email, Browser, Odoo, Calendar, etc.).

### Social Media Policy
Support for LinkedIn, Facebook, Instagram, and Twitter (X) including draft generation, approval workflow, publishing, and audit logs.

### Accounting Policy
Odoo Community Edition integration via JSON-RPC APIs for Invoices, Customers, Payments, Products, and Accounting summaries.

### CEO Briefing Policy
Weekly auto-generation of revenue/expense summaries, pending invoices, bottlenecks, subscription waste, upcoming deadlines, and recommended actions, saved to `Vault/Briefings/`.

### Autonomy Policy
Claude Code continues working until tasks are completed. The "Ralph Wiggum Stop Hook" is the default execution model (completion by task to Done or return of Completion Promise).

## Technology Stack & Coding Standards

### Stack Requirements
- **Python**: Version 3.14+
- **Node.js**: Version 24+
- **Odoo**: 19 Community Edition
- **Testing**: Playwright for UI automation
- **Documentation**: Markdown

### Quality & Programming Standards
- **Type Hints**: Strict, mandatory for all signatures.
- **Style Compliance**: PEP8 / Linters.
- **SOLID Principles**: Strict adherence.
- **Logging**: Mandatory, structured.
- **Testing**: Mandatory unit/integration tests.
- **Modular Packages**: Strict modularity.

## Development Workflow & Deliverables

### Development Lifecycle
Development MUST follow the Spec-Driven Development (SDD) process:
1. Specification (`spec.md`)
2. Implementation Plan (`plan.md`)
3. Task List (`tasks.md`)
4. Red-Green-Refactor
5. Prompt History Records (PHRs)

## Governance
This Constitution is the supreme authority. All amendments require version updates, ratification dates, and a detailed Sync Impact Report prepended to this file.

**Version**: 3.0.0 | **Ratified**: 2026-07-24 | **Last Amended**: 2026-07-24
