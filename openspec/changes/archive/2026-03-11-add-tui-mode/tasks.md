## 1. Core Services Extraction

- [x] 1.1 Create `core/services.py` with DictionaryService class
- [x] 1.2 Move load_dictionary, load_category_index to core
- [x] 1.3 Move search functions to core
- [x] 1.4 Move filter_browse to core
- [x] 1.5 Move validation functions to core
- [x] 1.6 Update CLI to use core services

## 2. CLI Entry Point Updates

- [x] 2.1 Add --tui / -t flag to argparse
- [x] 2.2 Add tui entry point import
- [x] 2.3 Route to TUI when flag is set

## 3. TUI Application Structure

- [x] 3.1 Create `tui/__init__.py`
- [x] 3.2 Create main TUI app class
- [x] 3.3 Set up prompt_toolkit application
- [x] 3.4 Create screen framework

## 4. TUI Screens

- [x] 4.1 Create search screen with live filtering
- [x] 4.2 Create browse screen with filters
- [x] 4.3 Create categories screen with tree view
- [x] 4.4 Create entry detail view

## 5. TUI Features

- [x] 5.1 Add keyboard navigation
- [x] 5.2 Add tab switching
- [x] 5.3 Add help overlay (? key)
- [x] 5.4 Add quit handling (q key)

## 6. Validation

- [x] 6.1 Test CLI commands still work
- [x] 6.2 Test TUI launches
- [x] 6.3 Test search in TUI
- [x] 6.4 Test browse in TUI
- [x] 6.5 Test categories in TUI
