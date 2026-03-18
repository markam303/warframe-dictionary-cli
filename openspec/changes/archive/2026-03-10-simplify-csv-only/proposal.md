# Change: Simplify to CSV-only with canonical schema

## Why
Current implementation has unnecessary complexity:
- JSON compatibility adds overhead
- Dictionary keyed by English term loses data (multiple subcategories)
- Loaders mix data loading with app behavior
- No strict validation on import

## What Changes
- Remove JSON loader completely, focus on CSV only
- Use canonical entry schema with Python-friendly names:
  - `english_name`, `polish_name`, `importance`, `description`, `notes`
  - `category`, `subcategory1`, `subcategory2`, `subcategory3`, `subcategory4`
- Store data as list of Entry objects (not flattened dict)
- Build lookup dictionaries separately for search performance
- Add strict validation on import (required fields, type checking)
- Keep loaders responsible only for reading/mapping

## Impact
- Affected specs: `cli` capability
- Affected code: `src/warframe_dictionary/loader/*.py`, `src/warframe_dictionary/search/search.py`
- Remove: JSON loader, JSON-related code
