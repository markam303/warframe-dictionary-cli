# Project Context

## Purpose
A CLI dictionary application for Warframe game terminology. Users type in English terms and the app searches through dictionary files (CSV/JSON) to find and display the Polish translations. The app supports multiple dictionary formats and provides a traditional lookup experience.

## Tech Stack
- **Runtime**: Python 3.x
- **CLI Framework**: Click or argparse (standard library)
- **Data Formats**: CSV (csv module), JSON (json module)
- **No external dependencies** required for core functionality

## Project Structure
```
warframe_dictionary/
├── dictionaries/
│   ├── warframe_dictionary.csv
│   └── warframe_dictionary.json
├── src/
│   └── (source files)
├── tests/
│   └── (test files)
├── pyproject.toml  # or setup.py
└── README.md
```

## Project Conventions

### Code Style
- **PEP 8** compliance
- Type hints for function signatures
- Docstrings for modules and public functions
- Lowercase with underscores for variable/function names (`snake_case`)
- Uppercase for constants (`UPPER_SNAKE_CASE`)
- Classes use `PascalCase`

### Architecture Patterns
- **Modular design**: Separate modules for:
  - `loader/` - Dictionary file loading (CSV, JSON)
  - `search/` - Search functionality
  - `cli/` - Command-line interface
- Single responsibility per module
- Pure functions where possible (no side effects)

### Testing Strategy
- pytest for test framework
- Tests located in `tests/` directory
- Test files: `test_*.py`
- Unit tests for core search/loader logic

### Git Workflow
- Branch naming: `feature/`, `bugfix/`, `hotfix/` prefixes
- Commit messages: imperative mood, concise (50 chars max for subject)
- Use GitHub Flow or simple main/develop branches

## Domain Context
- **Warframe**: Free-to-play action MMORPG by Digital Extremes
- **Dictionary**: English to Polish translations of game terms
- **Categories**: Mods, Warframes, Weapons, etc.
- **Importance**: Rating 1-5 indicating term frequency/relevance

## Data Structure

### JSON Format (dictionary of dictionaries)
```json
{
    "Category": {
        "Subcategory": {
            "English Term": {
                "pl": "Polish Translation",
                "importance": 5
            }
        }
    }
}
```

### CSV Format
```
Category,English Name,Polish Name,Importance (1-5)
```

## Important Constraints
- Support both CSV and JSON dictionary formats
- Case-insensitive search
- Exact match preferred, partial match as fallback
- Handle missing/invalid dictionary files gracefully

## External Dependencies
- None required (standard library only)
- Optional: click (if CLI needs rich interaction)
