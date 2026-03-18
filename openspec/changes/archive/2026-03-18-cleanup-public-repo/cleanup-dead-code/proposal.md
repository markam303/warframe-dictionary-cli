# Change: Cleanup Dead Code

## Why
Code review found several cleanup opportunities:
- Unused format_entry() function in ui/styling.py
- Unused attributes in TUI app (search_results, selected_index)
- Missing type hints in some places
- Inconsistent code patterns

## What Changes
- Remove unused format_entry() from ui/styling.py
- Remove unused attributes from TUI
- Add type hints to improve code quality

## Impact
- Modified: ui/styling.py, tui/app.py
- No breaking changes

## Breaking Changes
- NONE
