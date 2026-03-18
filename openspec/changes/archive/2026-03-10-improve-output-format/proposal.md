# Change: Improve CLI output format with category hierarchy and descriptions

## Why
The current output only shows category (e.g., `[Mods]`). Users need more context about what type of item they're looking at (e.g., `[Mods][Warframe]`, `[Mods][Primary]`). Additionally, adding item descriptions makes the output more informative and user-friendly.

## What Changes
- Display category hierarchy: `[Category][Subcategory]` (e.g., `[Mods][Warframe]`)
- Show item description when available (desc_en field from dictionary)
- Improve overall readability with better formatting

## Impact
- Affected files: src/warframe_dictionary/cli/main.py
- User-facing: richer, more informative output
