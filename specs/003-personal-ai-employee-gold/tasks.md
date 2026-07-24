# Task List: Personal AI Employee (Gold Tier)

**Branch**: `003-gold-tier-expansion` | **Date**: 2026-07-24 | **Plan**: [specs/003-personal-ai-employee-gold/plan.md](specs/003-personal-ai-employee-gold/plan.md)

## Milestone 1: Business Intelligence Layer
- **G-001**: Set up BI data directory structure. | **Deps**: None | **Prio**: P1 | **Est**: 1h | **Crit**: `vault/Business/` exists.
- **G-002**: Implement Revenue Tracker. | **Deps**: G-001 | **Prio**: P1 | **Est**: 4h | **Crit**: Logged revenue data.
- **G-003**: Implement Expense Tracker. | **Deps**: G-001 | **Prio**: P1 | **Est**: 4h | **Crit**: Logged expense data.
- **G-004**: Implement Subscription Tracker. | **Deps**: G-001 | **Prio**: P2 | **Est**: 4h | **Crit**: Logged subscription data.
- **G-005**: Implement Task Completion Analyst. | **Deps**: G-001 | **Prio**: P2 | **Est**: 4h | **Crit**: Metrics logged.
- **G-006**: Create BI Dashboard Generator. | **Deps**: G-002, G-003, G-004, G-005 | **Prio**: P1 | **Est**: 6h | **Crit**: Updates dashboard.
- **G-007**: Implement Weekly KPI Aggregator. | **Deps**: G-006 | **Prio**: P2 | **Est**: 4h | **Crit**: Aggregated report.
- **G-008**: BI Module Integration Testing. | **Deps**: G-002...G-007 | **Prio**: P2 | **Est**: 3h | **Crit**: All metrics accurate.

## Milestone 2: Odoo Integration
- **G-009**: Set up Docker Compose for Odoo/Postgres. | **Deps**: None | **Prio**: P1 | **Est**: 4h | **Crit**: Service operational.
- **G-010**: Implement Odoo JSON-RPC Client. | **Deps**: G-009 | **Prio**: P1 | **Est**: 6h | **Crit**: Client connects.
- **G-011**: Implement Authentication Manager. | **Deps**: G-010 | **Prio**: P1 | **Est**: 2h | **Crit**: Secure creds usage.
- **G-012**: Implement Odoo Customer Skill. | **Deps**: G-010 | **Prio**: P2 | **Est**: 4h | **Crit**: Data retrieved.
- **G-013**: Implement Odoo Invoice Skill. | **Deps**: G-010 | **Prio**: P1 | **Est**: 4h | **Crit**: Invoices created/queried.
- **G-014**: Implement Odoo Product Skill. | **Deps**: G-010 | **Prio**: P2 | **Est**: 4h | **Crit**: Data retrieved.
- **G-015**: Implement Odoo Payment Skill. | **Deps**: G-010 | **Prio**: P1 | **Est**: 4h | **Crit**: Payment tracked.
- **G-016**: Implement Odoo Accounting Summary Skill. | **Deps**: G-012...G-015 | **Prio**: P1 | **Est**: 6h | **Crit**: Correct summary.
- **G-017**: Implement Odoo Agent Skill Interface. | **Deps**: G-012...G-016 | **Prio**: P2 | **Est**: 4h | **Crit**: Standard skill interface.
- **G-018**: Odoo Integration Testing. | **Deps**: G-017 | **Prio**: P1 | **Est**: 4h | **Crit**: All APIs functional.

## Milestone 3: MCP Infrastructure
- **G-019**: Create MCP Base Abstraction Class. | **Deps**: None | **Prio**: P1 | **Est**: 3h | **Crit**: Unified interface.
- **G-020**: Implement Filesystem MCP Server. | **Deps**: G-019 | **Prio**: P2 | **Est**: 4h | **Crit**: File CRUD ops.
- **G-021**: Implement Email MCP Server. | **Deps**: G-019 | **Prio**: P1 | **Est**: 4h | **Crit**: Email sending.
- **G-022**: Implement Browser MCP Server. | **Deps**: G-019 | **Prio**: P2 | **Est**: 4h | **Crit**: Web interaction.
- **G-023**: Implement Calendar MCP Server. | **Deps**: G-019 | **Prio**: P2 | **Est**: 4h | **Crit**: Event scheduling.
- **G-024**: Implement Odoo MCP Server. | **Deps**: G-010, G-019 | **Prio**: P1 | **Est**: 4h | **Crit**: Odoo API wrapper.
- **G-025**: Implement MCP Registry Service. | **Deps**: G-019 | **Prio**: P1 | **Est**: 2h | **Crit**: Servers registered.
- **G-026**: Implement MCP Error Recovery Logic. | **Deps**: G-019 | **Prio**: P2 | **Est**: 4h | **Crit**: Server restart/retry.
- **G-027**: Implement MCP Health Checks. | **Deps**: G-025 | **Prio**: P2 | **Est**: 2h | **Crit**: Periodic check.

## Milestone 4: Social Media Automation
- **G-028**: Implement Facebook Skill. | **Deps**: None | **Prio**: P2 | **Est**: 4h | **Crit**: Publish/draft support.
- **G-029**: Implement Instagram Skill. | **Deps**: None | **Prio**: P2 | **Est**: 4h | **Crit**: Publish/draft support.
- **G-030**: Implement Twitter/X Skill. | **Deps**: None | **Prio**: P2 | **Est**: 4h | **Crit**: Publish/draft support.
- **G-031**: Implement Unified Social Draft Generator. | **Deps**: G-028, G-029, G-030 | **Prio**: P1 | **Est**: 6h | **Crit**: Drafts generated.
- **G-032**: Implement Social Approval Workflow. | **Deps**: G-031 | **Prio**: P1 | **Est**: 4h | **Crit**: Approval triggered.
- **G-033**: Implement Social Media Publisher. | **Deps**: G-032 | **Prio**: P1 | **Est**: 4h | **Crit**: Post published.
- **G-034**: Implement Social Audit Logging. | **Deps**: G-033 | **Prio**: P1 | **Est**: 2h | **Crit**: Action recorded.
- **G-035**: Implement Social Retry Logic. | **Deps**: G-033 | **Prio**: P2 | **Est**: 3h | **Crit**: Post retried on failure.

## Milestone 5: CEO Briefing
- **G-036**: Implement Weekly Audit Task. | **Deps**: G-007, G-016 | **Prio**: P1 | **Est**: 4h | **Crit**: Data retrieved.
- **G-037**: Implement Revenue/Expense Aggregator. | **Deps**: G-007 | **Prio**: P1 | **Est**: 4h | **Crit**: Correct figures.
- **G-038**: Implement Subscription/Bottleneck Analyzer. | **Deps**: G-004 | **Prio**: P2 | **Est**: 4h | **Crit**: Identified items.
- **G-039**: Implement Pending Task/Deadline Aggregator. | **Deps**: None | **Prio**: P2 | **Est**: 3h | **Crit**: Accurate list.
- **G-040**: Implement Business Recommendation Engine. | **Deps**: G-038, G-039 | **Prio**: P1 | **Est**: 6h | **Crit**: Logic returns action.
- **G-041**: Implement Markdown Report Generator. | **Deps**: G-037...G-040 | **Prio**: P1 | **Est**: 4h | **Crit**: Formatted report.
- **G-042**: Implement CEO Briefing Scheduler/Storage. | **Deps**: G-041 | **Prio**: P1 | **Est**: 2h | **Crit**: File in `vault/Briefings/`.

## Milestone 6: Business Audit
- **G-043**: Implement Unused Subscription Detector. | **Deps**: G-004 | **Prio**: P2 | **Est**: 4h | **Crit**: Identified items.
- **G-044**: Implement Duplicate Software Detector. | **Deps**: G-004 | **Prio**: P2 | **Est**: 4h | **Crit**: Identified items.
- **G-045**: Implement Late Invoice Detector. | **Deps**: G-013 | **Prio**: P1 | **Est**: 4h | **Crit**: Identified items.
- **G-046**: Implement Task Bottleneck Detector. | **Deps**: G-005 | **Prio**: P1 | **Est**: 4h | **Crit**: Identified items.
- **G-047**: Implement Recommendation Generator. | **Deps**: G-043...G-046 | **Prio**: P1 | **Est**: 4h | **Crit**: Actionable advice.
- **G-048**: Implement Business Health Score System. | **Deps**: G-047 | **Prio**: P2 | **Est**: 4h | **Crit**: Valid score calculated.

## Milestone 7: Autonomous Loop
- **G-049**: Implement Ralph Wiggum Loop Controller. | **Deps**: None | **Prio**: P1 | **Est**: 8h | **Crit**: Loop runs.
- **G-050**: Implement Task Lifecycle Management. | **Deps**: G-049 | **Prio**: P1 | **Est**: 6h | **Crit**: Task state transitions.
- **G-051**: Implement Completion Detection Engine. | **Deps**: G-050 | **Prio**: P1 | **Est**: 4h | **Crit**: Task completion status.
- **G-052**: Implement Completion Promise Handler. | **Deps**: G-051 | **Prio**: P1 | **Est**: 4h | **Crit**: Promise fulfilled.
- **G-053**: Implement Retry Strategy (Loop-wide). | **Deps**: G-049 | **Prio**: P2 | **Est**: 4h | **Crit**: Task retried.
- **G-054**: Implement Loop Monitor/Health Check. | **Deps**: G-049 | **Prio**: P2 | **Est**: 2h | **Crit**: Health status reported.

## Milestone 8: Reliability
- **G-055**: Implement Structured JSON Logger. | **Deps**: None | **Prio**: P1 | **Est**: 4h | **Crit**: JSON format logs.
- **G-056**: Implement Action-based Logging (Watcher/Planner/Skill/Approval/MCP). | **Deps**: G-055 | **Prio**: P1 | **Est**: 8h | **Crit**: All events logged.
- **G-057**: Implement Global Error Recovery/Handler. | **Deps**: G-055 | **Prio**: P1 | **Est**: 4h | **Crit**: No crashes.
- **G-058**: Implement Graceful Shutdown/Cleanup. | **Deps**: G-055 | **Prio**: P2 | **Est**: 2h | **Crit**: Clean termination.
- **G-059**: Implement Watchdog Monitor. | **Deps**: G-055 | **Prio**: P2 | **Est**: 3h | **Crit**: Processes monitored.

## Milestone 9: Testing
- **G-060**: Create Unit Test Infrastructure. | **Deps**: None | **Prio**: P1 | **Est**: 2h | **Crit**: Framework ready.
- **G-061**: Business Audit Module Tests. | **Deps**: G-043...G-048 | **Prio**: P2 | **Est**: 4h | **Crit**: Tests pass.
- **G-062**: CEO Briefing Module Tests. | **Deps**: G-036...G-042 | **Prio**: P2 | **Est**: 4h | **Crit**: Tests pass.
- **G-063**: Odoo Integration Tests. | **Deps**: G-009...G-018 | **Prio**: P1 | **Est**: 6h | **Crit**: Tests pass.
- **G-064**: MCP Server Integration Tests. | **Deps**: G-019...G-027 | **Prio**: P1 | **Est**: 6h | **Crit**: Tests pass.
- **G-065**: Social Media Integration Tests. | **Deps**: G-028...G-035 | **Prio**: P2 | **Est**: 6h | **Crit**: Tests pass.
- **G-066**: Ralph Wiggum Loop Tests. | **Deps**: G-049...G-054 | **Prio**: P1 | **Est**: 8h | **Crit**: Loop robustness.
- **G-067**: Reliability/Error Handling Tests. | **Deps**: G-055...G-059 | **Prio**: P2 | **Est**: 6h | **Crit**: No crashes on error.
- **G-068**: Full End-to-End Test Suite. | **Deps**: G-061...G-067 | **Prio**: P1 | **Est**: 10h | **Crit**: All pass.

## Milestone 10: Documentation
- **G-069**: Architecture Documentation Update. | **Deps**: None | **Prio**: P2 | **Est**: 4h | **Crit**: Gold architecture documented.
- **G-070**: README Update (Gold Tier Features). | **Deps**: None | **Prio**: P1 | **Est**: 2h | **Crit**: Features documented.
- **G-071**: Installation/Config Guide (Gold). | **Deps**: None | **Prio**: P1 | **Est**: 4h | **Crit**: Guide complete.
- **G-072**: Deployment Guide (Docker/Odoo). | **Deps**: G-009 | **Prio**: P1 | **Est**: 3h | **Crit**: Guide complete.
- **G-073**: Troubleshooting Guide. | **Deps**: None | **Prio**: P2 | **Est**: 3h | **Crit**: Guide complete.
- **G-074**: Developer/Extension Guide. | **Deps**: None | **Prio**: P2 | **Est**: 3h | **Crit**: Guide complete.
