"""Command-line interface for Warframe Dictionary."""

import argparse
import json
import logging
import os
import sys
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(name)s: %(message)s",
    stream=sys.stderr,
)

from ..core.constants import (
    DEFAULT_DICT_CSV,
    DEFAULT_DICT_PATH,
    KNOWN_CATEGORIES,
    MAX_SUBCATEGORY_LEVELS,
)
from ..core.services import parse_category
from ..loader.loader import load_category_index, load_dictionary
from ..models import Entry
from ..search.search import group_hierarchical
from ..ui.styling import LEVEL_COLORS, LEVEL_SEPARATORS, Colors, colorize, banner


def format_result(
    entry: Entry,
    include_description: bool = True,
    use_color: bool = True,
    show_subcategories: bool = True,
) -> str:
    """Format a single result for display."""
    term = entry.english_name
    polish = entry.polish_name
    category = entry.category
    subcategories = entry.subcategories
    importance = entry.importance
    description = entry.description

    term_str = colorize(term, Colors.BOLD, use_color)
    polish_str = colorize(polish, Colors.GREEN, use_color)
    output = f"{term_str} -> {polish_str}"

    if show_subcategories:
        parts = []
        if category:
            parts.append(category)
        if subcategories:
            parts.extend(subcategories)
        if parts:
            subcats_str = "➢".join(parts)
            output += f" [{subcats_str}]"

    if importance is not None:
        tier_str = colorize(f"[TIER: {importance}]", Colors.YELLOW, use_color)
        output += tier_str

    if include_description and description:
        desc_str = colorize(f"└─ {description}", Colors.GRAY, use_color)
        output += f"\n  {desc_str}"

    return output


def format_partial_results(results: list[Entry], use_color: bool = True) -> str:
    """Format partial search results for display."""
    if not results:
        return "Nie znaleziono wyników."

    header = colorize("Możliwe dopasowania:", Colors.BOLD, use_color)
    lines = [header]
    for entry in results:
        lines.append(f"  - {format_result(entry, use_color=use_color)}")
    return "\n".join(lines)


def format_browse_results(
    results: list[Entry],
    group: bool = True,
    use_color: bool = True,
) -> str:
    """Format browse results for display with hierarchical grouping."""
    if not results:
        return "Brak wyników."

    if group:
        hierarchical = group_hierarchical(results)
        header = colorize(f"Znaleziono {len(results)} wyników:", Colors.BOLD, use_color)
        lines = [header, ""]

        prev_key: tuple[str | None, ...] = (None,) * MAX_SUBCATEGORY_LEVELS

        def sort_key(item: tuple) -> tuple:
            return tuple("" if v is None else v for v in item[0])

        for key, items in sorted(hierarchical.items(), key=sort_key):
            changed = False
            for level_idx in range(MAX_SUBCATEGORY_LEVELS):
                if key[level_idx] != prev_key[level_idx]:
                    changed = True
                    break

            if changed:
                for level_idx in range(MAX_SUBCATEGORY_LEVELS):
                    level_name = key[level_idx]
                    if level_name is not None:
                        sep = LEVEL_SEPARATORS[level_idx]
                        color = LEVEL_COLORS[level_idx]
                        header_line = colorize(
                            f"{sep} {level_name.upper()} {sep}", color, use_color
                        )
                        lines.append(header_line)
                lines.append("")

            for entry in items:
                bullet = colorize("•", Colors.BRIGHT, use_color)
                term_str = colorize(entry.english_name, Colors.BOLD, use_color)
                polish_str = colorize(entry.polish_name, Colors.GREEN, use_color)
                tier_str = (
                    colorize(f" [TIER: {entry.importance}]", Colors.YELLOW, use_color)
                    if entry.importance
                    else ""
                )
                lines.append(f"  {bullet} {term_str} -> {polish_str}{tier_str}")

                if entry.description:
                    desc_str = colorize(
                        f"    └─ {entry.description}", Colors.GRAY, use_color
                    )
                    lines.append(desc_str)

            prev_key = key
            lines.append("")
        return "\n".join(lines)
    else:
        header = colorize(f"Znaleziono {len(results)} wyników:", Colors.BOLD, use_color)
        lines = [header, ""]
        for entry in results:
            bullet = colorize("•", Colors.BRIGHT, use_color)
            lines.append(f"  {bullet} {format_result(entry, use_color=use_color)}")
        return "\n".join(lines)


def export_to_csv(entries: list[Entry], file_path: str) -> bool:
    """Export entries to CSV file."""
    if not _validate_export_path(file_path):
        print(f"Błąd: Nieprawidłowa ścieżka pliku: {file_path}", file=sys.stderr)
        return False

    import csv

    try:
        with open(file_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(
                ["English Name", "Polish Name", "Category", "Importance", "Description"]
            )
            for entry in entries:
                writer.writerow(
                    [
                        entry.english_name,
                        entry.polish_name,
                        entry.category,
                        entry.importance or "",
                        entry.description,
                    ]
                )
        return True
    except IOError as e:
        print(f"Błąd zapisu do pliku CSV: {e}", file=sys.stderr)
        return False


def export_to_json(entries: list[Entry], file_path: str) -> bool:
    """Export entries to JSON file."""
    if not _validate_export_path(file_path):
        print(f"Błąd: Nieprawidłowa ścieżka pliku: {file_path}", file=sys.stderr)
        return False

    import json

    try:
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump([e.to_dict() for e in entries], f, ensure_ascii=False, indent=2)
        return True
    except IOError as e:
        print(f"Błąd zapisu do pliku JSON: {e}", file=sys.stderr)
        return False


def _validate_export_path(file_path: str) -> bool:
    """Validate export path to prevent path traversal attacks.

    Args:
        file_path: The path to validate

    Returns:
        True if path is safe, False otherwise
    """
    if not file_path:
        return False

    normalized = os.path.normpath(os.path.abspath(file_path))

    if ".." in file_path:
        return False

    if os.path.isabs(file_path):
        if not file_path.startswith(os.path.expanduser("~")):
            if not file_path.startswith("/tmp"):
                return False

    return True


def load_entries(file_path: Path | None) -> list[Entry]:
    """Load dictionary entries from file."""
    if file_path is None:
        csv_path = DEFAULT_DICT_PATH / DEFAULT_DICT_CSV

        if csv_path.exists():
            file_path = csv_path
        else:
            print(
                "Błąd: Nie znaleziono słownika. Umieść plik .csv w katalogu dictionaries/.",
                file=sys.stderr,
            )
            return []

    if not file_path.exists():
        print(
            f"Błąd: Nie znaleziono pliku słownikowego: {file_path}. Sprawdź, czy plik istnieje.",
            file=sys.stderr,
        )
        return []

    try:
        result = load_dictionary(file_path)
        if not result:
            print(
                f"Błąd: Słownik jest pusty lub nie zawiera prawidłowych wpisów: {file_path}",
                file=sys.stderr,
            )
            return []
        return result
    except FileNotFoundError as e:
        print(f"Błąd: {e}", file=sys.stderr)
        return []
    except ValueError as e:
        print(f"Błąd: {e}", file=sys.stderr)
        return []
    except Exception as e:
        logging.exception("Nieoczekiwany błąd podczas wczytywania słownika")
        return []


def cmd_search(args: argparse.Namespace) -> int:
    """Handle search command."""
    from ..core.services import DictionaryService

    entries = load_entries(args.dictionary)
    if not entries:
        return 1

    service = DictionaryService(entries)

    if args.reverse:
        result = (
            service.search_reverse(args.word, limit=args.limit)
            if args.limit
            else service.search_reverse(args.word)
        )
        search_type = "odwrotne"
    else:
        result = (
            service.search(args.word, limit=args.limit)
            if args.limit
            else service.search(args.word)
        )
        search_type = ""

    if result is None:
        print(
            f"Nie znaleziono tłumaczenia dla '{args.word}'. Spróbuj wpisać inną frazę lub użyj mniej znaków."
        )
        return 1

    use_color = args.color and not args.no_color

    if isinstance(result, list):
        display_results = result[: args.limit] if args.limit else result
        if args.limit and len(result) > args.limit:
            print(
                f"Wyświetlanych: {len(display_results)} / {len(result)} (limit: {args.limit})"
            )
        if args.json:
            print(
                json.dumps(
                    [e.to_dict() for e in display_results], ensure_ascii=False, indent=2
                )
            )
        else:
            if search_type:
                print(f"[Wyszukiwanie {search_type}]")
            print(format_partial_results(display_results, use_color=use_color))
    else:
        if args.json:
            print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
        else:
            if search_type:
                print(f"[Wyszukiwanie {search_type}]")
            print(format_result(result, use_color=use_color))

    return 0


def filter_browse(
    entries: list[Entry],
    importance: int | None = None,
    category: str | None = None,
    subcategory: str | None = None,
) -> list[Entry]:
    """Filter entries by criteria.

    Args:
        entries: List of Entry objects
        importance: Filter by importance level (1-5)
        category: Filter by category name
        subcategory: Filter by subcategory path (supports multiple like Warframe/Core)
                      Matches if ALL specified subcategories appear in the entry's subcategory hierarchy
    """
    results = []

    subcategory_filters = subcategory.split("/") if subcategory else []

    for entry in entries:
        if importance is not None and entry.importance != importance:
            continue
        if category and entry.category.lower() != category.lower():
            continue
        if subcategory_filters:
            entry_subcats_lower = [s.lower() for s in entry.subcategories]
            match = all(sf.lower() in entry_subcats_lower for sf in subcategory_filters)
            if not match:
                continue
        results.append(entry)

    def sort_key(entry: Entry) -> tuple:
        # Primary: entries with "Core" in any subcategory come first
        has_core = "core" in [s.lower() for s in entry.subcategories if s]
        core_first = 0 if has_core else 1
        # Secondary: sort by importance
        importance_val = entry.importance if entry.importance is not None else 0
        # Tertiary: alphabetical
        english_name = entry.english_name.lower() if entry.english_name else ""
        return (core_first, -importance_val, english_name)

    results.sort(key=sort_key)
    return results


def cmd_browse(args: argparse.Namespace) -> int:
    """Handle browse command."""
    entries = load_entries(args.dictionary)
    if not entries:
        return 1

    category, subcategory = parse_category(args.category)
    raw_data = None

    if category or args.subcategory:
        raw_data = load_category_index(args.dictionary)

    if category and raw_data:
        category_key = next(
            (k for k in raw_data.keys() if k.lower() == category.lower()), None
        )
        if category_key:
            is_category = True
            raw_data_case_normalized = {k.lower(): v for k, v in raw_data.items()}
            is_subcategory = (
                category.lower() in raw_data_case_normalized
                and isinstance(raw_data_case_normalized.get(category.lower()), dict)
            )
        else:
            is_category = False
            is_subcategory = any(
                category.lower() in [s.lower() for s in subcats]
                for subcats in raw_data.values()
                if isinstance(subcats, dict)
            )
        if not is_category and not is_subcategory:
            valid_cats = ", ".join(sorted(raw_data.keys()))
            print(
                f"Błąd: Kategoria '{category}' nie istnieje. "
                f"Dostępne kategorie: {valid_cats}",
                file=sys.stderr,
            )
            return 1
        if is_subcategory and not is_category:
            subcategory = category
            category = None
            if category_key:
                category = category_key

    subcategory_input = subcategory or args.subcategory

    if category and subcategory_input and raw_data:
        category_key = next(
            (k for k in raw_data.keys() if k.lower() == category.lower()), None
        )
        if category_key:
            subcategory_parts = subcategory_input.split("/")
            if len(subcategory_parts) == 1:
                if subcategory_input not in raw_data[category_key]:
                    valid_subcat_list = ", ".join(sorted(raw_data[category_key].keys()))
                    print(
                        f"Błąd: Podkategoria '{subcategory_input}' nie istnieje w kategorii '{category}'. "
                        f"Dostępne podkategorie: {valid_subcat_list}",
                        file=sys.stderr,
                    )
                    return 1
            else:
                category_key = next(
                    (k for k in raw_data.keys() if k.lower() == category.lower()), None
                )
                if not category_key:
                    print(
                        f"Błąd: Kategoria '{category}' nie istnieje w danych.",
                        file=sys.stderr,
                    )
                    return 1
                current_level = raw_data[category_key]
                for i, part in enumerate(subcategory_parts):
                    if part not in current_level:
                        if i == 0:
                            valid_subcat_list = ", ".join(sorted(current_level.keys()))
                            print(
                                f"Błąd: Podkategoria '{part}' nie istnieje w kategorii '{category}'. "
                                f"Dostępne podkategorie: {valid_subcat_list}",
                                file=sys.stderr,
                            )
                        else:
                            parent_path = "/".join(subcategory_parts[:i])
                            valid_subcat_list = ", ".join(sorted(current_level.keys()))
                            print(
                                f"Błąd: Podkategoria '{part}' nie istnieje w ścieżce '{category}/{parent_path}'. "
                                f"Dostępne podkategorie: {valid_subcat_list}",
                                file=sys.stderr,
                            )
                        return 1
                    if isinstance(current_level.get(part), dict):
                        current_level = current_level[part]

    results = filter_browse(
        entries,
        importance=args.importance,
        category=category,
        subcategory=subcategory_input,
    )

    if not results and subcategory_input:
        if raw_data:
            valid_cats = list(raw_data.keys())
            print(
                f"Błąd: Podkategoria '{subcategory_input}' nie istnieje. "
                f"Dostępne kategorie: {', '.join(sorted(valid_cats))}",
                file=sys.stderr,
            )
            return 1

    use_color = args.color and not args.no_color

    display_results = results[: args.limit] if args.limit else results
    if args.limit and len(results) > args.limit:
        print(
            f"Wyświetlanych: {len(display_results)} / {len(results)} (limit: {args.limit})"
        )

    if args.export_csv:
        if export_to_csv(display_results, args.export_csv):
            print(f"Wyniki wyeksportowane do {args.export_csv}")
            return 0
        return 1

    if args.export_json:
        if export_to_json(display_results, args.export_json):
            print(f"Wyniki wyeksportowane do {args.export_json}")
            return 0
        return 1

    if args.json:
        print(json.dumps([e.to_dict() for e in results], ensure_ascii=False, indent=2))
    else:
        print(format_browse_results(results, group=bool(results), use_color=use_color))

    return 0 if results else 1


def cmd_categories(args: argparse.Namespace) -> int:
    """Handle categories command."""
    raw_data = load_category_index(args.dictionary)
    if not raw_data:
        print(
            "Błąd: Nie znaleziono słownika. Umieść plik .csv w katalogu dictionaries/.",
            file=sys.stderr,
        )
        return 1

    use_color = args.color and not args.no_color

    header = colorize("Dostępne kategorie:", Colors.BOLD, use_color)
    lines = [header, ""]
    for category, subcategories in sorted(raw_data.items()):
        if isinstance(subcategories, dict):
            subcats = list(subcategories.keys())
            cat_header = colorize(
                f"━━━ {category} ({len(subcats)}) ━━━", Colors.CYAN, use_color
            )
            lines.append(cat_header)
            for subcat in sorted(subcats):
                bullet = colorize("•", Colors.BRIGHT, use_color)
                lines.append(f"  {bullet} {subcat}")
            lines.append("")

    print("\n".join(lines))
    return 0


def main() -> int:
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        prog="wfdt",
        description=banner,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        add_help=False,
    )
    parser.add_argument(
        "-h", "--help", action="store_true", help="Wyświetl pomoc i zakończ"
    )
    parser.add_argument(
        "-t",
        "--tui",
        action="store_true",
        help="Uruchom tryb interaktywny TUI",
    )

    subparsers = parser.add_subparsers(dest="command", help="Dostępne polecenia")

    search_parser = subparsers.add_parser("search", help="Wyszukaj słowo")
    search_parser.add_argument("word", nargs="?", help="Słowo do wyszukania")
    search_parser.add_argument(
        "-r",
        "--reverse",
        action="store_true",
        help="Wyszukaj odwrotnie (polski -> angielski)",
    )
    search_parser.add_argument(
        "-d",
        "--dictionary",
        type=Path,
        default=None,
        help="Ścieżka do pliku słownikowego",
    )
    search_parser.add_argument(
        "--json", action="store_true", help="Wyświetl wyniki jako JSON"
    )
    search_parser.add_argument(
        "-l",
        "--limit",
        type=int,
        default=None,
        help="Limit wyników (brak = brak limitu)",
    )
    search_parser.add_argument(
        "--color",
        action="store_true",
        default=True,
        help="Włącz kolory (domyślnie włączone)",
    )
    search_parser.add_argument("--no-color", action="store_true", help="Wyłącz kolory")

    browse_parser = subparsers.add_parser("browse", help="Przeglądaj słownik")
    browse_parser.add_argument(
        "-i", "--importance", type=int, choices=[1, 2, 3, 4, 5], help="Tier [1-5]"
    )
    browse_parser.add_argument(
        "-c", "--category", type=str, help="Kategoria (np. Mods, Primary)"
    )
    browse_parser.add_argument(
        "-s", "--subcategory", type=str, help="Podkategoria (np. Warframe, Secondary)"
    )
    browse_parser.add_argument(
        "-l",
        "--limit",
        type=int,
        default=None,
        help="Limit wyników (brak = brak limitu)",
    )
    browse_parser.add_argument(
        "-d",
        "--dictionary",
        type=Path,
        default=None,
        help="Ścieżka do pliku słownikowego",
    )
    browse_parser.add_argument(
        "--json", action="store_true", help="Wyświetl wyniki jako JSON"
    )
    browse_parser.add_argument(
        "--export-csv", type=str, metavar="FILE", help="Eksportuj wyniki do pliku CSV"
    )
    browse_parser.add_argument(
        "--export-json", type=str, metavar="FILE", help="Eksportuj wyniki do pliku JSON"
    )
    browse_parser.add_argument(
        "--color",
        action="store_true",
        default=True,
        help="Włącz kolory (domyślnie włączone)",
    )
    browse_parser.add_argument("--no-color", action="store_true", help="Wyłącz kolory")

    categories_parser = subparsers.add_parser(
        "categories", help="Wyświetl dostępne kategorie"
    )
    categories_parser.add_argument(
        "-d",
        "--dictionary",
        type=Path,
        default=None,
        help="Ścieżka do pliku słownikowego",
    )
    categories_parser.add_argument(
        "--color",
        action="store_true",
        default=True,
        help="Włącz kolory (domyślnie włączone)",
    )
    categories_parser.add_argument(
        "--no-color", action="store_true", help="Wyłącz kolory"
    )

    args = parser.parse_args()

    if args.tui:
        try:
            from ..tui.app import run_tui
        except ImportError as e:
            print(f"Błąd importu modułu TUI: {e}", file=sys.stderr)
            return 1

        return run_tui()

    if args.help or args.command is None:
        parser.print_help()
        return 0

    if args.command == "search":
        if not args.word:
            print(
                "Błąd: Podaj słowo do wyszukania. Użycie: wfdt search [słowo]",
                file=sys.stderr,
            )
            return 1
        return cmd_search(args)
    elif args.command == "browse":
        if not any([args.importance, args.category, args.subcategory]):
            print(
                "Błąd: Podaj przynajmniej jeden filtr. Użycie: wfdt browse -i [1-5] lub wfdt browse -c [kategoria]. Przykład: wfdt browse -i 5",
                file=sys.stderr,
            )
            return 1
        return cmd_browse(args)
    elif args.command == "categories":
        return cmd_categories(args)

    return 0


if __name__ == "__main__":
    sys.exit(main())
