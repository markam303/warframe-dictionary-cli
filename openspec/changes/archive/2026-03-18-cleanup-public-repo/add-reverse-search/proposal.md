# Change: Add Reverse Search (Polish → English)

## Why
Users may know the Polish term and need the English equivalent. Reverse search is a common use case.

## What Changes
- New command: `/revsearch` or `-r` flag in CLI
- Search by Polish name, return English
- Works identically to forward search but on polish_name field

## CLI Usage
```bash
wfdt search -r Żywotność
wfdt revsearch Żywotność
```

## TUI Usage
- In search screen: type `!term` to search reverse
- Or use `/revsearch` command

## Impact
- Modified: cli/main.py, tui/app.py, core/services.py
- New: reverse_search() method in DictionaryService

## Breaking Changes
- NONE
