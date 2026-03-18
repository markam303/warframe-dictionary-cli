# Change: Unify browse output style and add category browsing

## Why
Currently, `wfdt browse -i 5` shows a flat list while `wfdt browse -i 5 -c Mods` shows results grouped by subcategory with headers. Users want:
1. All browse outputs to be grouped by subcategory (consistent style)
2. Ability to browse through all available categories (not just Mods)
3. Clear documentation of available categories

## What Changes
- Modify browse output to always group by subcategory when displaying results
- Add ability to list all available categories via CLI help or new flag
- Support all dictionary categories: Mods, Resources_And_Currencies, Relics_And_Void, Combat_Mechanics, UI_And_Foundry
- Update README.md with category information and usage examples

## Impact
- Affected specs: `cli` capability
- Affected code: `src/warframe_dictionary/cli/main.py`
- Affected docs: `README.md`
