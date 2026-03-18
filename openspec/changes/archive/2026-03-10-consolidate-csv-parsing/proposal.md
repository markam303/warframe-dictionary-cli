# Change: Consolidate CSV parsing to eliminate code duplication

## Why
The CLI had duplicate CSV parsing logic in main.py (load_raw_dict function) that was nearly identical to the CSV loading in csv_loader.py. This violates DRY principles and makes maintenance harder.

## What Changes
- Add `load_categories_index()` function to csv_loader.py that returns hierarchical category/subcategory structure
- Add `load_category_index()` wrapper function in loader.py
- Remove `load_raw_dict()` from main.py
- Update cmd_browse and cmd_categories to use consolidated function

## Impact
- Affected specs: `cli` capability
- Affected code: `src/warframe_dictionary/loader/csv_loader.py`, `src/warframe_dictionary/loader/loader.py`, `src/warframe_dictionary/cli/main.py`
- Eliminates ~42 lines of duplicate code
