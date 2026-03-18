# Change: Improve error messages with more context

## Why
Current error messages are too generic and don't help users understand what went wrong or how to fix it.

## What Changes
- Expand error handling to cover more edge cases:
  - Invalid file format
  - Empty dictionary
  - Invalid JSON/CSV structure
  - Invalid arguments
- Make each error message informative about:
  - What happened
  - Why it happened (if known)
  - How to fix it (suggestion)
- Apply to all commands: search, browse, categories

## Impact
- Affected specs: `cli` capability
- Affected code: `src/warframe_dictionary/cli/main.py`, `src/warframe_dictionary/loader/loader.py`
