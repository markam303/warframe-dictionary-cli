# Change: Unify Category Parsing

## Why
Code review found inconsistent category parsing between entry points:
- `cli/main.py` has parse_category() function
- `tui/app.py` has _parse_browse_input() with different logic
- `tui/app.py` has _handle_browse_options() with yet another variant
- Hardcoded KNOWN_CATEGORIES duplicated in TUI

This causes different behavior depending on entry point.

## What Changes
- Move parse_category() to core/services.py as a method
- Use unified logic in both CLI and TUI
- Remove duplicate KNOWN_CATEGORIES

## Impact
- Modified: core/services.py, cli/main.py, tui/app.py
- No breaking changes

## Breaking Changes
- NONE
