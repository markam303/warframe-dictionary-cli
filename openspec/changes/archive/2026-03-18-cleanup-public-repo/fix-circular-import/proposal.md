# Change: Fix Circular Import and Centralize Constants

## Why
A code review identified a circular import risk between loader and CLI modules:
- `loader/loader.py` imports `from ..cli.main import DEFAULT_DICT_PATH`
- This creates tight coupling and is fragile

Additionally, hardcoded paths appear in multiple locations:
- `cli/main.py` defines DEFAULT_DICT_PATH
- `core/services.py` duplicates the same path logic

## What Changes
- Create `core/constants.py` with single source of truth for paths
- Update all modules to import from central location
- Remove circular import from loader

## Impact
- New file: `core/constants.py`
- Modified: `loader/loader.py`, `cli/main.py`, `core/services.py`
- No breaking changes

## Breaking Changes
- NONE
