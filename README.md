# Warframe Dictionary

CLI dictionary application for Warframe game terminology - English to Polish translations.

## Installation

### Using uv (recommended)
```bash
uv venv
uv pip install -e .
```

### Using pip
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

### Dependencies
- Python 3.8+
- prompt_toolkit (for TUI mode)

## Usage

### CLI Mode

```bash
wfdt <word>
```

### TUI Mode (Interactive)

```bash
wfdt --tui
wfdt -t
```

## CLI Examples

### Search

```bash
# Search for a term (exact match)
wfdt search Vitality

# Search with case-insensitive match
wfdt search vitality

# Partial match (shows suggestions)
wfdt search Guard

# Reverse search (Polish -> English)
wfdt search -r Żywotność

# Output as JSON
wfdt search Vitality --json
```

### Browse

```bash
# Browse all items with importance 5 (grouped by subcategory)
wfdt browse -i 5

# Browse items by category or subcategory (system figures out which)
wfdt browse -c Mods
wfdt browse -c Warframe
wfdt browse -c Melee
wfdt browse -c Primary_Rifle
wfdt browse -c Resources_And_Currencies
wfdt browse -c Credits

# Browse with importance and category/subcategory
wfdt browse -i 5 -c Warframe

# Browse with category and subcategory together
wfdt browse -c Mods/Warframe
wfdt browse -c Mods/Warframe/Core

# Export results to CSV
wfdt browse -c Mods --export-csv results.csv

# Export results to JSON
wfdt browse -i 5 --export-json results.json

# Output as JSON
wfdt browse -i 5 --json
```

### List Available Categories

```bash
# Show all categories and subcategories from default dictionary
wfdt categories

# Show categories from a specific dictionary file
wfdt categories -d custom_dictionary.csv
```

## TUI Mode

Launch the interactive TUI shell:

```bash
wfdt --tui
wfdt -t
```

### TUI Commands

| Command | Description |
|--------|-------------|
| `/search <term>` or just type | Search for a term |
| `/revsearch <term>` or `/r` | Reverse search (Polish → English) |
| `/browse` | Enter browse mode |
| `/browse -i <1-5>` | Filter by tier |
| `/browse -c <category>` | Filter by category |
| `/categories` | Show all categories |
| `/color` | Manage colors |
| `/commands` or `/?` | Show all commands |
| `/history` | Show search history |
| `/export <csv\|json> <filename>` | Export browse results |
| `/help` | Show help |
| `/clear` | Clear screen |
| `/quit` | Exit TUI |

### TUI Navigation

- Type a search term to search
- Use `/browse` to switch to browse mode
- Use `/categories` to view all categories
- Use `/quit` or `q` to exit

## Available Categories and Subcategories

Use `wfdt categories` to see the full list. Main categories:
- **Mods** - Warframe, weapon, and companion mods
- **Resources and Currencies** - In-game resources and currencies
- **Relics and Void** - Void relics and mission terms
- **Combat Mechanics** - Damage types and combat stats
- **UI and Foundry** - Crafting and UI terminology

You can also use any subcategory directly with `-c` (e.g., `-c Warframe`, `-c Melee`, `-c Credits`).

## Importance Tiers

| Tier | Description |
|------|-------------|
| 5 | Most important/frequently used terms |
| 4 | Important terms |
| 3 | Common terms |
| 2 | Uncommon terms |
| 1 | Rare terms |

## Options

### Global Options

| Option | Description |
|--------|-------------|
| `-h, --help` | Show help message |
| `-t, --tui` | Launch interactive TUI mode |

### Search Options

| Option | Description |
|--------|-------------|
| `word` | Word to search for |
| `-r, --reverse` | Search reverse (Polish → English) |
| `-d, --dictionary` | Path to dictionary file |
| `--json` | Output results as JSON |
| `--color` | Enable colors (default) |
| `--no-color` | Disable colors |

### Browse Options

| Option | Description |
|--------|-------------|
| `-i, --importance` | Filter by importance tier (1-5) |
| `-c, --category` | Filter by category or subcategory (e.g., Mods, Warframe, Melee) |
| `-s, --subcategory` | Filter by subcategory (alternative to -c) |
| `-d, --dictionary` | Path to dictionary file |
| `--json` | Output results as JSON |
| `--export-csv FILE` | Export results to CSV file |
| `--export-json FILE` | Export results to JSON file |
| `--color` | Enable colors (default) |
| `--no-color` | Disable colors |

### Categories Options

| Option | Description |
|--------|-------------|
| `-d, --dictionary` | Path to dictionary file |
| `--color` | Enable colors (default) |
| `--no-color` | Disable colors |

## Dictionary Files

The app looks for dictionaries in the `dictionaries/` folder:
- `warframe_dictionary` (default)
- Other dictionary files available in the folder

## Development

```bash
# Run tests
pytest

# Install dev dependencies
uv pip install -e ".[dev]"
```
