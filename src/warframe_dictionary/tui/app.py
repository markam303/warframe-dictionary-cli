"""TUI application for Warframe Dictionary."""

import json
import re
from pathlib import Path
from typing import Optional

from prompt_toolkit import PromptSession
from prompt_toolkit.completion import WordCompleter
from prompt_toolkit.formatted_text import ANSI, HTML
from prompt_toolkit.history import InMemoryHistory

from ..core.services import DictionaryService
from ..core.constants import KNOWN_CATEGORIES
from ..ui.styling import (
    BOX_BOTTOM_LEFT,
    BOX_BOTTOM_RIGHT,
    BOX_HORIZONTAL,
    BOX_TOP_LEFT,
    BOX_TOP_RIGHT,
    BOX_VERTICAL,
    COLOR_SCHEMES,
    Colors,
    banner,
    colorize,
    get_color,
)


CONFIG_DIR = Path.home() / ".wfdt"
CONFIG_FILE = CONFIG_DIR / "config.json"

VALID_COLOR_SCHEMES = list(COLOR_SCHEMES.keys()) + ["none"]
MAX_CONFIG_SIZE = 64 * 1024  # 64KB limit to prevent DoS


def load_config() -> dict:
    """Load config from file."""
    try:
        if CONFIG_FILE.exists():
            if CONFIG_FILE.stat().st_size > MAX_CONFIG_SIZE:
                return {"color_scheme": "default"}
            with open(CONFIG_FILE) as f:
                config = json.load(f)
                scheme = config.get("color_scheme", "default")
                if scheme not in VALID_COLOR_SCHEMES:
                    return {"color_scheme": "default"}
                return config
    except (json.JSONDecodeError, IOError):
        pass
    return {"color_scheme": "default"}


def save_config(config: dict):
    """Save config to file with validation."""
    scheme = config.get("color_scheme", "default")
    if scheme not in VALID_COLOR_SCHEMES:
        scheme = "default"

    try:
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        with open(CONFIG_FILE, "w") as f:
            json.dump({"color_scheme": scheme}, f)
    except IOError as e:
        print(f"Warning: Could not save config: {e}")


class TUIApp:
    """Interactive TUI application for Warframe Dictionary."""

    MAX_HISTORY_SIZE = 50

    COMMANDS = [
        "/search",
        "/s",
        "/revsearch",
        "/r",
        "/browse",
        "/b",
        "/categories",
        "/cat",
        "/c",
        "/color",
        "/help",
        "/h",
        "/history",
        "/commands",
        "/?",
        "/limit",
        "/export",
        "/clear",
        "/cls",
        "/quit",
        "/q",
    ]

    def __init__(self):
        config = load_config()
        self.color_scheme = config.get("color_scheme", "default")
        self.current_screen = "search"
        self.history = InMemoryHistory()
        self.result_limit: int | None = None

        self.completer = WordCompleter(
            self.COMMANDS,
            ignore_case=True,
            meta_dict={
                "/search": "ekran wyszukiwania",
                "/s": "ekran wyszukiwania",
                "/revsearch": "wyszukiwanie odwrotne (PL->EN)",
                "/r": "wyszukiwanie odwrotne (PL->EN)",
                "/browse": "ekran przeglądania",
                "/b": "ekran przeglądania",
                "/categories": "lista kategorii",
                "/cat": "lista kategorii",
                "/c": "lista kategorii",
                "/color": "zarządzaj kolorami",
                "/help": "pokaż pomoc",
                "/h": "pokaż pomoc",
                "/history": "pokaż historię wyszukiwania",
                "/commands": "pokaż wszystkie komendy",
                "/?": "pokaż wszystkie komendy",
                "/limit": "ustaw limit wyników (np. /limit 25)",
                "/export": "eksportuj wyniki (csv/json)",
                "/clear": "wyczyść ekran",
                "/cls": "wyczyść ekran",
                "/quit": "wyjdź",
                "/q": "wyjdź",
            },
        )

        self.session = PromptSession(
            history=self.history,
            enable_history_search=True,
            completer=self.completer,
        )

    def _colorize(self, text: str, key: str = "primary") -> str:
        """Colorize text using current color scheme."""
        color = get_color(self.color_scheme, key)
        return colorize(text, color) if color else text

    def _strip_ansi(self, text: str) -> str:
        """Remove ANSI escape codes for accurate length calculation."""
        return re.sub(r"\x1b\[[0-9;]*m", "", text)

    def _pad_visual(self, text: str, width: int) -> str:
        """Pad text to visual width, accounting for ANSI escape codes."""
        visual_len = len(self._strip_ansi(text))
        padding = width - visual_len
        return text + " " * max(padding, 0)

    def _format_help_line(self, cmd: str, desc: str, width: int = 24) -> str:
        """Format a help line with proper visual width accounting for ANSI codes."""
        colored_cmd = self._colorize(cmd, "highlight")
        return f"  {self._pad_visual(colored_cmd, width)} ➜ {desc}"

    def _get_input(self, prompt: str) -> str:
        """Get input with history support via arrow keys."""
        colored_prompt = ANSI(self._colorize(prompt, "primary"))
        user_input = self.session.prompt(colored_prompt).strip()

        if user_input and not user_input.startswith("/"):
            self.history.append_string(user_input)

        return user_input

    def _box(
        self,
        content: str,
        title: str = "",
        width: int = 50,
    ) -> str:
        """Create a box with optional title."""
        lines = content.split("\n")
        stripped_lines = [self._strip_ansi(line) for line in lines]
        max_len = max(len(line) for line in stripped_lines)
        if title:
            max_len = max(max_len, len(self._strip_ansi(title)) + 2)
        width = max(max_len + 2, 56)

        top = f"{BOX_TOP_LEFT}{BOX_HORIZONTAL * (width - 2)}{BOX_TOP_RIGHT}"
        bottom = f"{BOX_BOTTOM_LEFT}{BOX_HORIZONTAL * (width - 2)}{BOX_BOTTOM_RIGHT}"

        result = [top]

        if title:
            title_stripped = self._strip_ansi(title)
            inner_width = width - 3  # Subtract │, │, and one extra space
            left_pad = (inner_width - len(title_stripped)) // 2
            right_pad = inner_width - len(title_stripped) - left_pad
            result.append(
                f"{BOX_VERTICAL} {self._colorize(title, 'primary')}{' ' * left_pad}{' ' * right_pad}{BOX_VERTICAL}"
            )
            result.append(f"{BOX_VERTICAL}{BOX_HORIZONTAL * (width - 2)}{BOX_VERTICAL}")
        else:
            result.append(f"{BOX_VERTICAL}{BOX_HORIZONTAL * (width - 2)}{BOX_VERTICAL}")

        for line in lines:
            line_stripped = self._strip_ansi(line)
            padding = width - len(line_stripped) - 3
            result.append(f"{BOX_VERTICAL} {line}{' ' * max(padding, 1)}{BOX_VERTICAL}")

        result.append(bottom)
        return "\n".join(result)

    def run(self):
        """Run the TUI application."""
        from ..core import get_service

        self.service = get_service()

        welcome_content = f"""
{self._colorize(banner, "primary")}
     {self._colorize("Tryb Interaktywny TUI", "highlight")}
 {self._colorize("Wpisz /help dla dostępnych komend", "muted")}
"""
        print(welcome_content)

        while True:
            try:
                if self.current_screen == "search":
                    self._run_search_screen()
                elif self.current_screen == "browse":
                    self._run_browse_screen()
                elif self.current_screen == "categories":
                    self._run_categories_screen()
                else:
                    print(f"Nieznany ekran: {self.current_screen}")
                    break
            except KeyboardInterrupt:
                print("\n\nDo widzenia!")
                break
            except EOFError:
                print("\n\nDo widzenia!")
                break

    def _run_search_screen(self):
        """Run the search screen."""
        help_text = (
            f"{self._colorize('/search', 'highlight'):<24} ➜ wyszukaj\n"
            f"{self._colorize('/browse', 'highlight'):<24} ➜ przejdź do przeglądania\n"
            f"{self._colorize('/categories', 'highlight'):<24} ➜ przejdź do kategorii\n"
            f"{self._colorize('/color', 'highlight'):<24} ➜ zarządzaj kolorami\n"
            f"{self._colorize('/help', 'highlight'):<24} ➜ pokaż pomoc\n"
            f"{self._colorize('/quit', 'highlight'):<24} ➜ wyjdź"
        )
        print(self._box(help_text, "WYSZUKIWANIE"))
        print()

        while True:
            try:
                user_input = self._get_input("wfdt > ")
            except (KeyboardInterrupt, EOFError):
                return

            if not user_input:
                continue

            if user_input.startswith("/"):
                self._handle_command(user_input)
                if self.current_screen != "search":
                    break
            else:
                self._handle_search(user_input)

    def _run_browse_screen(self):
        """Run the browse screen."""
        help_text = (
            f"{self._colorize('-i <1-5>', 'highlight'):<24} ➜ filtruj po tier (np. -i 5)\n"
            f"{self._colorize('-c <kat/podk>', 'highlight'):<24} ➜ filtruj po kategorii/podkategorii\n"
            f"{self._colorize('/search', 'highlight'):<24} ➜ przejdź do wyszukiwania\n"
            f"{self._colorize('/categories', 'highlight'):<24} ➜ przejdź do kategorii\n"
            f"{self._colorize('/color', 'highlight'):<24} ➜ zarządzaj kolorami\n"
            f"{self._colorize('/help', 'highlight'):<24} ➜ pomoż\n"
            f"{self._colorize('/quit', 'highlight'):<24} ➜ wyjdź\n\n"
            f"{self._colorize('Wpisz filtry, np: -i 5 -c Mods', 'muted')}"
        )
        print(self._box(help_text, "PRZEGLĄDANIE"))
        print()

        self._browse_importance = None
        self._browse_category = None
        self._browse_subcategory = None

        while True:
            try:
                user_input = self._get_input("wfdt/browse > ")
            except (KeyboardInterrupt, EOFError):
                return

            if not user_input:
                self._show_browse_results()
                continue

            if user_input.startswith("/"):
                self._handle_command(user_input)
                if self.current_screen != "browse":
                    break
            else:
                self._parse_browse_input(user_input)
                self._show_browse_results()

    def _parse_browse_input(self, user_input: str):
        """Parse browse filters from user input."""
        parts = user_input.split()
        importance = None
        category = None
        subcategory = None

        i = 0
        while i < len(parts):
            opt = parts[i]
            if opt == "-i" and i + 1 < len(parts):
                try:
                    importance = int(parts[i + 1])
                    if not 1 <= importance <= 5:
                        print("Tier musi być w zakresie 1-5")
                        importance = None
                except ValueError:
                    print("Nieprawidłowa wartość tier")
                    importance = None
                i += 2
            elif opt == "-c" and i + 1 < len(parts):
                value = parts[i + 1]
                category_index = self.service.get_categories()

                if "/" in value:
                    first_part = value.split("/")[0]
                    if (
                        first_part.lower() in KNOWN_CATEGORIES
                        or first_part in category_index
                    ):
                        category = first_part
                        subcategory = value.split("/", 1)[1]
                    else:
                        subcategory = value
                else:
                    is_valid, is_subcategory, error = self.service.validate_category(
                        value, category_index
                    )

                    if not is_valid:
                        print(error)
                    elif is_subcategory:
                        subcategory = value
                    else:
                        category = value
                i += 2
            else:
                if opt.startswith("-"):
                    print(f"Nieznana opcja: {opt}")
                i += 1

        self._browse_importance = importance
        self._browse_category = category
        self._browse_subcategory = subcategory

    def _show_browse_results(self):
        """Show browse results with current filters."""
        results = self.service.browse(
            importance=self._browse_importance,
            category=self._browse_category,
            subcategory=self._browse_subcategory,
        )

        if not results:
            print("Brak wyników dla podanych filtrów")
        else:
            self._display_browse_results(results)

    def _run_categories_screen(self):
        """Run the categories screen."""
        categories = self.service.get_categories()

        content_lines = []
        for category, subcats in sorted(categories.items()):
            content_lines.append(
                self._colorize(
                    f"📁 {category} ({len(subcats)} podkategorii)", "primary"
                )
            )
            for subcat in sorted(subcats.keys()):
                content_lines.append(f"    └── {subcat}")
            content_lines.append("")

        help_text = (
            f"{self._colorize('/categories', 'highlight'):<24} ➜ pokaż kategorie\n"
            f"{self._colorize('/browse -c <k>', 'highlight'):<24} ➜ przeglądaj kategorię\n"
            f"{self._colorize('/search', 'highlight'):<24} ➜ przejdź do wyszukiwania\n"
            f"{self._colorize('/color', 'highlight'):<24} ➜ zarządzaj kolorami\n"
            f"{self._colorize('/help', 'highlight'):<24} ➜ pomoż\n"
            f"{self._colorize('/quit', 'highlight'):<24} ➜ wyjdź"
        )

        print(self._box(help_text, "KATEGORIE"))
        print()

        for line in content_lines:
            print(line)

        while True:
            try:
                user_input = self._get_input("wfdt/categories > ")
            except (KeyboardInterrupt, EOFError):
                return

            if not user_input:
                continue

            if user_input.startswith("/"):
                self._handle_command(user_input)
                if self.current_screen != "categories":
                    break
            else:
                print("Nieznana komenda. Użyj /help dla listy komend.")

    def _handle_command(self, command: str):
        """Handle a command."""
        parts = command.split()
        cmd = parts[0].lower()

        if cmd == "/quit" or cmd == "/q":
            raise EOFError()

        elif cmd == "/help" or cmd == "/h":
            help_text = (
                f"{self._colorize('KOLORY:', 'secondary')}\n"
                f"{self._format_help_line('/color', 'pokaż bieżący schemat')}\n"
                f"{self._format_help_line('/color default', 'domyślny (niebieski)')}\n"
                f"{self._format_help_line('/color high_contrast', 'wysoki kontrast')}\n"
                f"{self._format_help_line('/color monochrome', 'monochromatyczny')}\n"
                f"{self._format_help_line('/color pastel', 'pastelowe kolory')}\n"
                f"{self._format_help_line('/color none', 'wyłącz kolory')}\n\n"
                f"{self._colorize('NAWIGACJA:', 'secondary')}\n"
                f"{self._format_help_line('/search', 'ekran wyszukiwania')}\n"
                f"{self._format_help_line('/revsearch, /r', 'wyszukiwanie odwrotne (PL->EN)')}\n"
                f"{self._format_help_line('/browse', 'ekran przeglądania')}\n"
                f"{self._format_help_line('/categories', 'lista kategorii')}\n"
                f"{self._format_help_line('/commands', 'pokaż wszystkie komendy')}\n\n"
                f"{self._colorize('WYSZUKIWANIE:', 'secondary')}\n"
                f"  Na ekranie wpisz frazę bez / aby wyszukać\n"
                f"  Obsługuje częściowe dopasowanie (np. war = warframe)\n\n"
                f"{self._colorize('PRZEGLĄDANIE:', 'secondary')}\n"
                f"{self._format_help_line('-i <1-5>', 'filtruj po tier (ważność 1=najwyższa)')}\n"
                f"{self._format_help_line('-c <kategoria>', 'filtruj po kategorii lub podkategorii')}\n"
                f"{self._format_help_line('/export', 'eksportuj wyniki (csv/json)')}\n"
                f"  Przykłady:\n"
                f"{self._format_help_line('-i 5', 'pokaż tylko tier 5 (najmniej ważne)', 22)}\n"
                f"{self._format_help_line('-c Mods', 'pokaż kategorię Mods', 22)}\n"
                f"{self._format_help_line('-c Warframe', 'pokaż podkategorię Warframe', 22)}\n"
                f"{self._format_help_line('-i 3 -c Weapons', 'tier 3 w kategorii Weapons', 22)}\n\n"
                f"{self._colorize('INNE:', 'secondary')}\n"
                f"{self._format_help_line('/limit [n]', 'limit wyników (np. /limit 25)')}\n"
                f"{self._format_help_line('/history', 'pokaż historię wyszukiwania')}\n"
                f"{self._format_help_line('/clear', 'wyczyść ekran')}\n\n"
                f"{self._colorize('UWAGA:', 'accent')} Kategorie i podkategorie wykrywane są automatycznie\n"
                f"  -c przyjmuje zarówno kategorie jak i podkategorie"
            )
            print(self._box(help_text, "POMOC"))
            print()

        elif cmd == "/commands" or cmd == "/?":
            commands = [
                ("/search, /s", "ekran wyszukiwania"),
                ("/revsearch, /r", "wyszukiwanie odwrotne (PL->EN)"),
                ("/browse, /b", "ekran przeglądania"),
                ("/categories, /cat", "lista kategorii"),
                ("/color", "zarządzaj kolorami"),
                ("/help, /h", "pokaż pomoc"),
                ("/limit [n]", "limit wyników (np. /limit 25)"),
                ("/history", "pokaż historię wyszukiwania"),
                ("/commands, /?", "pokaż wszystkie komendy"),
                ("/export", "eksportuj wyniki (csv/json)"),
                ("/clear, /cls", "wyczyść ekran"),
                ("/quit, /q", "wyjdź"),
            ]
            print(self._colorize("Dostępne komendy:", "bold"))
            for cmd_list, desc in commands:
                print(self._format_help_line(cmd_list, desc, 26))

        elif cmd == "/color":
            if len(parts) > 1:
                scheme = parts[1]
                if scheme in COLOR_SCHEMES or scheme == "none":
                    self.color_scheme = scheme
                    save_config({"color_scheme": scheme})
                    print(f"Schemat kolorów zmieniony na: {scheme}")
                else:
                    print(
                        f"Nieznany schemat. Dostępne: {', '.join(COLOR_SCHEMES.keys())}, none"
                    )
            else:
                print(f"Bieżący schemat: {self.color_scheme}")

        elif cmd == "/history":
            history_list = self.history.get_strings()
            if not history_list:
                print("Brak historii wyszukiwania")
            else:
                print(self._colorize("Historia wyszukiwania:", "bold"))
                for i, item in enumerate(reversed(history_list[-10:]), 1):
                    print(f"  {i}. {item}")

        elif cmd == "/limit":
            if len(parts) > 1:
                try:
                    limit_val = int(parts[1])
                    if limit_val <= 0:
                        self.result_limit = None
                        print(f"Limit wyników zresetowany (brak limitu)")
                    else:
                        self.result_limit = limit_val
                        print(f"Limit wyników ustawiony na: {limit_val}")
                except ValueError:
                    print(f"Błąd: '{parts[1]}' nie jest liczbą")
            else:
                if self.result_limit is None:
                    print(f"Aktualny limit: brak (wyświetlane są wszystkie wyniki)")
                else:
                    print(f"Aktualny limit: {self.result_limit} wyników")

        elif cmd == "/search" or cmd == "/s":
            self.current_screen = "search"

        elif cmd == "/browse" or cmd == "/b":
            self.current_screen = "browse"

        elif cmd == "/categories" or cmd == "/cat" or cmd == "/c":
            if cmd == "/c" and len(parts) > 1:
                self.current_screen = "browse"
                self._handle_browse_options(parts[1:])
            else:
                self.current_screen = "categories"

        elif cmd == "/clear" or cmd == "/cls":
            print("\033[2J\033[H", end="")

        elif cmd == "/revsearch" or cmd == "/r":
            if len(parts) > 1:
                self._handle_reverse_search(" ".join(parts[1:]))
            else:
                print("Podaj frazę do wyszukania")

        elif cmd == "/export":
            if len(parts) > 2:
                fmt = parts[1].lower()
                filename = " ".join(parts[2:])
                if fmt == "csv":
                    results = self.service.browse(
                        importance=self._browse_importance,
                        category=self._browse_category,
                        subcategory=self._browse_subcategory,
                    )
                    if results:
                        from ..cli.main import export_to_csv

                        if export_to_csv(results, filename):
                            print(f"Wyniki wyeksportowane do {filename}")
                    else:
                        print("Brak wyników do eksportu")
                elif fmt == "json":
                    results = self.service.browse(
                        importance=self._browse_importance,
                        category=self._browse_category,
                        subcategory=self._browse_subcategory,
                    )
                    if results:
                        from ..cli.main import export_to_json

                        if export_to_json(results, filename):
                            print(f"Wyniki wyeksportowane do {filename}")
                    else:
                        print("Brak wyników do eksportu")
                else:
                    print("Obsługiwane formaty: csv, json")
            else:
                print("Użycie: /export <csv|json> <nazwa_pliku>")
                print("Eksportuje wyniki przeglądania do pliku")

        else:
            print(f"Nieznana komenda: {cmd}")

    def _handle_search(self, term: str):
        """Handle a search query."""
        if not term:
            print("Podaj frazę do wyszukania")
            return

        result = self.service.search(term)

        if result is None:
            print(f"Nie znaleziono tłumaczenia dla '{term}'")
            print("Spróbuj wpisać mniej znaków lub inną frazę")
        elif isinstance(result, list):
            display_results = (
                result[: self.result_limit] if self.result_limit else result
            )
            print(self._colorize(f"\nZnaleziono {len(result)} wyników:", "bold"))
            if self.result_limit and len(result) > self.result_limit:
                print(
                    self._colorize(
                        f"Wyświetlanych: {len(display_results)} (limit: {self.result_limit})",
                        "muted",
                    )
                )
            for i, entry in enumerate(display_results, 1):
                tier = (
                    self._colorize(f" [TIER: {entry.importance}]", "highlight")
                    if entry.importance
                    else ""
                )
                subcats = (
                    self._colorize(
                        "[" + " > ".join(entry.subcategories) + "]", "secondary"
                    )
                    if entry.subcategories
                    else ""
                )
                english = self._colorize(entry.english_name, "bold")
                polish = self._colorize(entry.polish_name, "primary")
                print(f"  {i}. {english} -> {polish}{tier}{subcats}")
                if entry.description:
                    print(self._colorize(f"     └─ {entry.description}\n", "muted"))
        else:
            entry = result
            tier = (
                self._colorize(f" [TIER: {entry.importance}]", "highlight")
                if entry.importance
                else ""
            )
            subcats = (
                self._colorize("[" + " > ".join(entry.subcategories) + "]", "secondary")
                if entry.subcategories
                else ""
            )
            english = self._colorize(entry.english_name, "bold")
            polish = self._colorize(entry.polish_name, "primary")
            print(f"\n{english} -> {polish}{tier} {subcats}")
            if entry.description:
                print(self._colorize(f"     └─ Opis: {entry.description}\n", "muted"))

    def _handle_reverse_search(self, term: str):
        """Handle a reverse search query (Polish -> English)."""
        if not term:
            print("Podaj frazę do wyszukania")
            return

        print(self._colorize("[Wyszukiwanie odwrotne]", "accent"))

        result = self.service.search_reverse(term)

        if result is None:
            print(f"Nie znaleziono tłumaczenia dla '{term}'")
            print("Spróbuj wpisać mniej znaków lub inną frazę")
        elif isinstance(result, list):
            display_results = (
                result[: self.result_limit] if self.result_limit else result
            )
            print(self._colorize(f"\nZnaleziono {len(result)} wyników:", "bold"))
            if self.result_limit and len(result) > self.result_limit:
                print(
                    self._colorize(
                        f"Wyświetlanych: {len(display_results)} (limit: {self.result_limit})",
                        "muted",
                    )
                )
            for i, entry in enumerate(display_results, 1):
                tier = (
                    self._colorize(f" [TIER: {entry.importance}]", "highlight")
                    if entry.importance
                    else ""
                )
                subcats = (
                    self._colorize(
                        "[" + " > ".join(entry.subcategories) + "]", "secondary"
                    )
                    if entry.subcategories
                    else ""
                )
                english = self._colorize(entry.english_name, "bold")
                polish = self._colorize(entry.polish_name, "primary")
                print(f"  {i}. {polish} -> {english}{tier}{subcats}")
                if entry.description:
                    print(self._colorize(f"     └─ {entry.description}\n", "muted"))
        else:
            entry = result
            tier = (
                self._colorize(f" [TIER: {entry.importance}]", "highlight")
                if entry.importance
                else ""
            )
            subcats = (
                self._colorize("[" + " > ".join(entry.subcategories) + "]", "secondary")
                if entry.subcategories
                else ""
            )
            english = self._colorize(entry.english_name, "bold")
            polish = self._colorize(entry.polish_name, "primary")
            print(f"\n{polish} -> {english}{tier} {subcats}")
            if entry.description:
                print(self._colorize(f"     └─ Opis: {entry.description}\n", "muted"))

    def _handle_browse_options(self, options: list[str]):
        """Handle browse command options."""
        importance = None
        category = None
        subcategory = None

        i = 0
        while i < len(options):
            opt = options[i]
            if opt == "-i" and i + 1 < len(options):
                try:
                    importance = int(options[i + 1])
                    if not 1 <= importance <= 5:
                        print(" w zakresie 1-5")
                        return
                except ValueError:
                    print("Nieprawidłowa wartość tier")
                    return
                i += 2
            elif opt == "-c" and i + 1 < len(options):
                category = options[i + 1]
                i += 2
            elif opt == "-s" and i + 1 < len(options):
                subcategory = options[i + 1]
                i += 2
            else:
                i += 1

        results = self.service.browse(
            importance=importance,
            category=category,
            subcategory=subcategory,
        )

        if not results:
            print("Brak wyników dla podanych filtrów")
        else:
            self._display_browse_results(results)

    def _display_browse_results(self, results: list):
        """Display browse results."""
        print(self._colorize(f"\nZnaleziono {len(results)} wyników:", "bold"))

        hierarchical = self.service.group_hierarchical(results)

        def sort_key(item: tuple) -> tuple:
            return tuple("" if v is None else v for v in item[0])

        prev_key = (None,) * 5
        for key, items in sorted(hierarchical.items(), key=sort_key):
            for level_idx in range(5):
                level_name = key[level_idx]
                if level_name is not None:
                    indent = "  " * level_idx
                    sep = "──" if level_idx > 0 else "━━━━"
                    level_color = get_color(
                        self.color_scheme,
                        ["primary", "secondary", "tertiary", "accent", "highlight"][
                            level_idx
                        ],
                    )
                    print(
                        colorize(
                            f"{indent}{sep} {level_name.upper()} {sep}",  # type: ignore
                            level_color,
                        )
                    )

            for entry in items:
                tier = (
                    self._colorize(f" [TIER: {entry.importance}]", "highlight")
                    if entry.importance
                    else ""
                )
                english = self._colorize(entry.english_name, "bold")
                polish = self._colorize(entry.polish_name, "primary")
                print(f"  • {english} -> {polish}{tier}")
                if entry.description:
                    print(self._colorize(f"      └─ {entry.description}", "muted"))


def run_tui() -> int:
    """Run the TUI application."""
    app = TUIApp()
    app.run()
    return 0
