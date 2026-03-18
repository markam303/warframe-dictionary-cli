# Change: Unify category/subcategory search and add category listing command

## Why
Currently, users must use separate `-c` (category) and `-s` (subcategory) flags, which is confusing. Additionally, users need a way to discover available categories when using different dictionary files.

## What Changes
- Support both separate flags and unified syntax:
  - `-c Mods` → shows all items from Mods category
  - `-s Warframe` → shows all items from Warframe subcategory (across all categories)
  - `-c Mods -s Warframe` → shows items from Mods category, Warframe subcategory
  - `-c Mods/Warframe` → alternative unified syntax (same as above)
- Add `wfdt categories` command to list all available categories and subcategories
- Update README.md with category information and new command

## Impact
- Affected specs: `cli` capability
- Affected code: `src/warframe_dictionary/cli/main.py`
- Affected docs: `README.md`
