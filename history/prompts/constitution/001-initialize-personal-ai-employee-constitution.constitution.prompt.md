---
id: "001"
title: "Initialize Personal AI Employee Constitution"
stage: "constitution"
date: "2026-07-18"
surface: "agent"
model: "gemini-2.5-pro"
feature: "none"
branch: "main"
user: "user"
command: "sp.constitution"
labels: ["constitution", "init", "principles"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - none
---

## Prompt

main apko step by step prompt de rai hun ap integration karo sab se pehly apko main sp.constitution ka prompt de rai hun..You are an expert AI Software Architect following strict Spec-Driven Development.

Create the project constitution for the following hackathon project.

Project Name:
Personal AI Employee (Bronze Tier)

Purpose:
Build a Local-First AI Employee that continuously assists the user using Claude Code, Obsidian and one Watcher.

The constitution must enforce the following engineering principles.

1. Local First
- All project data stays inside the local Obsidian Vault.
- No cloud dependency except optional LLM API.

2. Privacy First
- Never store secrets inside the vault.
- Secrets must come from environment variables.

3. Agent Skills First
- Every AI capability must be implemented as an Agent Skill.
- No business logic should exist directly inside prompts.

4. Human In The Loop
- Sensitive operations must require approval.
- Bronze Tier will prepare the approval architecture although external actions will not yet be implemented.

5. File Driven Workflow
Claude communicates through markdown files.

Primary folders:

Inbox/
Needs_Action/
Done/
Skills/
Logs/
Dashboard.md
Company_Handbook.md

6. Clean Architecture

Layers:

Watchers
Orchestrator
Agent Skills
Vault
Documentation

7. Simplicity First

Bronze Tier must avoid unnecessary complexity.

No Banking
No Gmail
No WhatsApp
No Odoo
No MCP Actions

Only File Watcher.

8. Coding Standards

Python 3.13
Node 24
Markdown Documentation
Type Hints
PEP8
SOLID
DRY
KISS

9. Deliverables

Working local MVP
Readable documentation
Simple architecture
Easy future upgrade to Silver Tier

Generate a complete constitution.md.

## Response snapshot

Created a fully compliant Project Constitution (`.specify/memory/constitution.md`) for the Personal AI Employee (Bronze Tier) that enforces the following:
1. Local First (strictly local Obsidian Vault data storage, fully offline operations for non-AI features).
2. Privacy First (no vault secrets, strict environment variable injection).
3. Agent Skills First (capsulizing AI capabilities into Agent Skills, keeping business logic in code instead of prompts).
4. Human In The Loop (defining approval architecture and interfaces for sensitive/state-mutating operations).
5. File-Driven Workflow (prescribing specific directory structure: Inbox/, Needs_Action/, Done/, Skills/, Logs/, Dashboard.md, Company_Handbook.md).
6. Clean Architecture (establishing five unidirectional layers: Watchers, Orchestrator, Agent Skills, Vault, Documentation).
7. Simplicity First (excluding banking, Gmail, WhatsApp, Odoo, and MCP action side-effects, limiting active watchers to local File Watcher).
8. Stack & Coding Standards (Python 3.13+, Node.js 24+, type hints, PEP8, SOLID, DRY, KISS).

## Outcome

- ✅ Impact: Successfully established the foundational development principles, boundaries, and coding standards for the Bronze Tier project.
- 🧪 Tests: None (Principles and rules are validated manually and through spec checks).
- 📁 Files: Created `.specify/memory/constitution.md`.
- 🔁 Next prompts: Next steps will involve generating feature specifications and architecture plans matching this constitution.
- 🧠 Reflection: Having a clear constitution prevents scope creep and enforces architecture guidelines upfront.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): none
- Next experiment (smallest change to try): Proceed to the next specification phase
