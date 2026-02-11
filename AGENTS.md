# Cursor Agent Plugin Development Guide

## Overview

This is the Cursor IDE agent plugin for agent-manager. It merges `.cursor` directories from hierarchical repositories into `~/.cursor`.

## Project Structure

```
am_agent_cursor/
├── am_agent_cursor/
│   ├── __init__.py      # Package exports
│   └── cursor.py        # Main Agent class
├── tests/
│   ├── __init__.py
│   └── test_cursor.py   # Unit tests
├── pyproject.toml       # Package configuration
└── README.md            # User documentation
```

## Key Differences from Claude Agent

1. **No SDK dependency**: Unlike am_agent_claude, this plugin doesn't require a separate SDK
2. **No project scope**: Cursor's project-level config (`.cursorrules`) is managed directly in projects
3. **Simpler initialization**: Just creates the directory structure, no external tool invocation

## Testing

```bash
# Run tests
pytest tests/ -v

# With coverage
pytest tests/ --cov=am_agent_cursor
```

## Plugin Registration

The plugin registers via entry points in `pyproject.toml`:

```toml
[project.entry-points."agent_manager.agents"]
cursor = "am_agent_cursor.cursor:Agent"
```
