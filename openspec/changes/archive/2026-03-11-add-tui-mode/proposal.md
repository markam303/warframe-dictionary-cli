# Change: Add TUI Interactive Shell Mode

## Why
Users need an interactive way to explore the dictionary beyond simple command-line queries. Power users and newcomers alike benefit from a discoverable, navigable interface that shows available options, provides live search feedback, and allows browsing through categories interactively.

## What Changes

### Architecture
- Extract core business logic to shared `core/services.py` module
- Both CLI and TUI use the same backend services
- No duplicated behavior or validation logic

### CLI (Unchanged)
- Keep all existing commands: `search`, `browse`, `categories`
- Add `--tui` / `-t` flag to launch TUI mode

### TUI Mode
- Interactive shell-like interface using prompt_toolkit
- Tab-based navigation: Search / Browse / Categories
- Live search with keyboard navigation
- Category tree browser
- Entry detail view with full information
- Keyboard shortcuts for common operations

## Impact
- Affected specs: `cli` capability
- New code: `src/warframe_dictionary/tui/` module
- Refactored: Extract services to `src/warframe_dictionary/core/`
- CLI remains fully backward compatible

## Breaking Changes
- NONE. All existing CLI commands work exactly as before.

## User-Facing Examples

### CLI (unchanged)
```bash
wfdt search vitality          # Exact match
wfdt browse -i 5 -c Mods     # Browse mods tier 5
wfdt categories               # List categories
```

### TUI (new)
```bash
wfdt --tui                   # Launch interactive shell
wfdt -t                      # Short flag
```
