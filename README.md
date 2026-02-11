# am-agent-cursor

A Cursor IDE agent plugin for [agent-manager](https://github.com/john-westcott-iv/agent-manager).

## Overview

This plugin enables agent-manager to merge hierarchical configurations into Cursor IDE's global configuration directory (`~/.cursor`). This allows you to manage Cursor commands and other configurations across multiple repositories with a priority-based hierarchy.

## Installation

```bash
pip install am-agent-cursor
```

Or install from source:

```bash
cd am_agent_cursor
pip install -e .
```

## Usage

Once installed, the `cursor` agent will be automatically discovered by agent-manager.

### Configuration

Add `.cursor` directories to your hierarchy repositories:

```
my-org-config/
└── .cursor/
    └── commands/
        └── init.md

my-personal-config/
└── .cursor/
    └── commands/
        └── custom-command.md
```

### Running

```bash
# Run all agents (including cursor)
agent-manager run

# Run only the cursor agent
agent-manager run --agent cursor
```

### Output

The cursor agent merges configurations to `~/.cursor/`:

```
~/.cursor/
└── commands/
    └── init.md          # Merged from hierarchy
    └── custom-command.md
```

## Scopes

The cursor agent supports the following scopes:

| Scope | Directory | Description |
|-------|-----------|-------------|
| `default` | `~/.cursor` | Alias for `user` scope |
| `user` | `~/.cursor` | User-level Cursor configuration |

Note: Unlike Claude, Cursor doesn't have a well-defined global project-level configuration. Project-specific rules typically use `.cursorrules` or `.cursor/rules/` which are managed directly in the project repository.

## How It Works

1. The agent scans `.cursor` directories in each hierarchy repository
2. Files are merged according to the hierarchy priority (higher priority overwrites)
3. Merged files are written to `~/.cursor/`
4. Metadata headers are added to track file sources

## Cursor Commands

Files placed in `.cursor/commands/` become available as slash commands in Cursor:

- `commands/init.md` → `/init` command
- `commands/jira.md` → `/jira` command

## License

Apache-2.0
