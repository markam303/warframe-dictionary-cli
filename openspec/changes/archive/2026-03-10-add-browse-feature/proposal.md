# Change: Add browse command to filter and list dictionary items

## Why
Users want to explore the dictionary by filtering items based on importance level and category. This allows browsing e.g., "all mods with importance 5" or "all Primary weapons with importance 4".

## What Changes
- Add `browse` subcommand to CLI
- Filter options:
  - `--importance` / `-i`: Filter by importance level (1-5)
  - `--category` / `-c`: Filter by category (e.g., Mods, Primary)
  - `--subcategory` / `-s`: Filter by subcategory (e.g., Warframe, Secondary)
- When filtering by importance + category: show all matching items
- When filtering by importance + category: group by subcategory

## Impact
- Affected files: src/warframe_dictionary/cli/main.py, src/warframe_dictionary/search/search.py
- New CLI command: `wfdt browse -i 5 -c Mods`
