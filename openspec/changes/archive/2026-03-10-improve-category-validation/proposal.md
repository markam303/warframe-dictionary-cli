# Change: Improve category/subcategory validation with informative error messages

## Why
When users provide invalid category or subcategory values, the CLI shows "Brak wyników" (no results) which is confusing. Users need to know when they've made a mistake and what valid options are available.

## What Changes
- Validate category exists when using `-c` flag
- Validate subcategory exists when using `-s` flag
- Display available options when validation fails
- Show clean error messages without logging output for invalid paths

## Impact
- Affected specs: `cli` capability
- Affected code: `src/warframe_dictionary/cli/main.py`, `src/warframe_dictionary/loader/csv_loader.py`

## User-Facing Changes
- `browse -c InvalidCategory` → "Błąd: Kategoria 'InvalidCategory' nie istnieje. Dostępne kategorie: ..."
- `browse -c Mods -s InvalidSubcategory` → "Błąd: Podkategoria 'InvalidSubcategory' nie istnieje w kategorii 'Mods'. Dostępne podkategorie: ..."
- `browse -s InvalidSubcategory` → "Błąd: Podkategoria 'InvalidSubcategory' nie istnieje. Dostępne kategorie: ..."
- `categories -d /nonexistent/path.csv` → Clean error without logging output
