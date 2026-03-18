# Change: Unify output styles across all commands

## Why
After adding colors to browse and search outputs, other outputs (categories command, partial search results) don't match the new style. Need to unify all outputs for consistent user experience.

## What Changes
- Add colors to `categories` command output (headers, bullets)
- Add colors to partial search results output
- Ensure consistent formatting across all commands

## Impact
- Affected specs: `cli` capability
- Affected code: `src/warframe_dictionary/cli/main.py`
