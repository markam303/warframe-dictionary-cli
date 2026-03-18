# Change: Consolidate Search Logic

## Why
Code review found duplicate search/browse logic in multiple locations:
- `search/search.py` has search_exact, search_partial, group_hierarchical
- `core/services.py` has the same functions
- `cli/main.py` has filter_browse function

This creates maintenance burden and risk of inconsistency.

## What Changes
- Ensure all search/browse logic lives in `core/services.py`
- Remove duplicate implementations from `search/search.py`
- Update CLI and TUI to use service methods

## Impact
- Modified: `core/services.py`, `search/search.py`, `cli/main.py`, `tui/app.py`
- Removed: duplicate functions
- No breaking changes

## Breaking Changes
- NONE
