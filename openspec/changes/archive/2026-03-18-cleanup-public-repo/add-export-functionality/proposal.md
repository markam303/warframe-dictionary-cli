# Change: Add Export Functionality

## Why
Users may want to save browse results for external use, documentation, or sharing.

## What Changes
- Export browse results to CSV
- Export browse results to JSON
- CLI: `--export-csv` and `--export-json` flags
- TUI: `/export` command

## CLI Usage
```bash
wfdt browse -c Mods/Warframe --export-csv results.csv
wfdt browse -i 5 --export-json results.json
```

## TUI Usage
```
/export csv filename
/export json filename
```

## Output Format
- CSV: english_name, polish_name, category, importance, description
- JSON: Array of entry objects

## Impact
- Modified: cli/main.py, tui/app.py
- New: export utility functions

## Breaking Changes
- NONE
