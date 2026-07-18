# Architecture Documentation

## Watcher
Monitors `vault/` using `watchdog`. Triggers file moves to `vault/Needs_Action/`.

## Vault
Handles initialization and logging.

## Skills
Modular logic using `BaseSkill` interface.

## Logging
Logs events to `vault/Logs/app.log` with timestamp, action, and destination.

## Claude Code
Used as the orchestrator to manage task execution based on files in `Needs_Action/`.

## Future MCP
Will enable external tool connections in Silver Tier.
