# Change: Add colors to CLI output

## Why
CLI output lacks visual hierarchy, making it harder to scan. Adding colors will improve readability and user experience.

## What Changes
- Add ANSI colors to the output:
  - Category/Subcategory headers (`━━━ [Name] ━━━`) - cyan
  - TIER indicators (`[TIER: X]`) - yellow
  - Polish translation - green
  - Bullet point (`•`) - bright
- Use standard library only (no external dependencies)
- Make colors optional with a `--color/--no-color` flag

## Impact
- Affected specs: `cli` capability
- Affected code: `src/warframe_dictionary/cli/main.py`
