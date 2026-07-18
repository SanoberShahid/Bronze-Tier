# Personal AI Employee (Bronze Tier)

A local-first, privacy-centric AI employee for Obsidian Vault management.

## Project Overview
Automates vault management and task processing through a local file watcher.

## Architecture
- **Watcher**: Monitors `vault/` for new files.
- **Orchestrator**: Manages task flow.
- **Agent Skills**: Executable logic modules (`skills/`).
- **Vault**: Manages file storage and initialization.
- **Logging**: Audit logs in `vault/Logs/app.log`.

## Folder Structure
```text
/
├── app/          # Source code
├── vault/        # Obsidian Vault
├── Logs/         # Audit logs
└── docs/         # Architecture documentation
```

## Installation
1. Ensure Python 3.13+ is installed.
2. `pip install watchdog`

## Running
`python -m app.main`

## Bronze Tier Features
- Automatic Vault Init
- File Watcher (auto-move to Needs_Action)
- Basic Agent Skills (read, write dashboard)
- Audit Logging

## Future Silver Roadmap
- MCP Actions
- LLM Task Planning

## Security Notes
- No secrets in vault. Use environment variables.
