"""Core services for Warframe Dictionary.

This module provides shared business logic used by both CLI and TUI interfaces.
"""

from pathlib import Path
from typing import Any

from ..loader.csv_loader import load_categories_index, load_entries
from ..loader.loader import load_dictionary
from ..models import Entry

from .constants import DEFAULT_DICT_CSV, DEFAULT_DICT_PATH, KNOWN_CATEGORIES


class DictionaryService:
    """Unified service for dictionary operations."""

    def __init__(self, entries: list[Entry] | None = None):
        """Initialize service with optional pre-loaded entries."""
        self._entries = entries
        self._category_index: dict[str, dict[str, list]] | None = None

    @property
    def entries(self) -> list[Entry]:
        """Get entries, loading if necessary."""
        if self._entries is None:
            self._entries = self._load_default_entries()
        return self._entries

    def reload(self, file_path: Path | None = None) -> None:
        """Reload entries from file."""
        self._entries = None
        self._category_index = None
        if file_path:
            self._entries = load_entries(file_path)

    def _load_default_entries(self) -> list[Entry]:
        """Load entries from default path."""
        if DEFAULT_DICT_PATH.exists():
            default_csv = DEFAULT_DICT_PATH / DEFAULT_DICT_CSV
            if default_csv.exists():
                return load_entries(default_csv)
        return []

    def search(self, term: str, limit: int | None = None) -> Entry | list[Entry] | None:
        """Search for exact match first, then partial matches.

        Args:
            term: Search term
            limit: Maximum number of results (None = no limit)

        Returns:
            Exact match Entry, list of partial matches, or None
        """
        exact = self.search_exact(term)
        if exact:
            return exact

        partial = self.search_partial(term, limit=limit)
        if partial:
            return partial

        return None

    def search_exact(self, term: str) -> Entry | None:
        """Search for exact term match (case-insensitive).

        Args:
            term: Search term

        Returns:
            Entry if found, None otherwise
        """
        term_lower = term.lower()
        for entry in self.entries:
            if entry.english_name.lower() == term_lower:
                return entry
        return None

    def search_partial(self, term: str, limit: int | None = None) -> list[Entry]:
        """Search for partial term matches (case-insensitive).

        Args:
            term: Search term
            limit: Maximum number of results (None = no limit)

        Returns:
            List of matching Entries sorted by importance
        """
        term_lower = term.lower()
        matches = [e for e in self.entries if term_lower in e.english_name.lower()]
        matches.sort(
            key=lambda x: x.importance if x.importance is not None else 0, reverse=True
        )
        return matches[:limit] if limit else matches

    def search_reverse(
        self, term: str, limit: int | None = None
    ) -> Entry | list[Entry] | None:
        """Search by Polish term (reverse search).

        Args:
            term: Polish search term
            limit: Maximum number of results (None = no limit)

        Returns:
            Exact match Entry, list of partial matches, or None
        """
        exact = self.search_reverse_exact(term)
        if exact:
            return exact

        partial = self.search_reverse_partial(term, limit=limit)
        if partial:
            return partial

        return None

    def search_reverse_exact(self, term: str) -> Entry | None:
        """Search for exact Polish term match (case-insensitive).

        Args:
            term: Polish search term

        Returns:
            Entry if found, None otherwise
        """
        term_lower = term.lower()
        for entry in self.entries:
            if entry.polish_name.lower() == term_lower:
                return entry
        return None

    def search_reverse_partial(
        self, term: str, limit: int | None = None
    ) -> list[Entry]:
        """Search for partial Polish term matches (case-insensitive).

        Args:
            term: Polish search term
            limit: Maximum number of results (None = no limit)

        Returns:
            List of matching Entries sorted by importance
        """
        term_lower = term.lower()
        matches = [e for e in self.entries if term_lower in e.polish_name.lower()]
        matches.sort(
            key=lambda x: x.importance if x.importance is not None else 0, reverse=True
        )
        return matches[:limit] if limit else matches

    def browse(
        self,
        importance: int | None = None,
        category: str | None = None,
        subcategory: str | None = None,
    ) -> list[Entry]:
        """Browse/filter entries by criteria.

        Args:
            importance: Filter by importance level (1-5)
            category: Filter by category name
            subcategory: Filter by subcategory path

        Returns:
            List of matching Entries sorted by importance
        """
        results = []
        subcategory_filters = subcategory.split("/") if subcategory else []

        for entry in self.entries:
            if importance is not None and entry.importance != importance:
                continue
            if category and entry.category.lower() != category.lower():
                continue
            if subcategory_filters:
                entry_subcats_lower = [s.lower() for s in entry.subcategories]
                match = all(
                    sf.lower() in entry_subcats_lower for sf in subcategory_filters
                )
                if not match:
                    continue
            results.append(entry)

        def sort_key(entry: Entry) -> tuple:
            has_core = "core" in [s.lower() for s in entry.subcategories if s]
            core_first = 0 if has_core else 1
            importance_val = entry.importance if entry.importance is not None else 0
            english_name = entry.english_name.lower() if entry.english_name else ""
            return (core_first, -importance_val, english_name)

        results.sort(key=sort_key)
        return results

    def get_categories(self) -> dict[str, dict[str, list]]:
        """Get category/subcategory index.

        Returns:
            Dict mapping category -> subcategory -> []
        """
        if self._category_index is None:
            default_csv = DEFAULT_DICT_PATH / DEFAULT_DICT_CSV
            if default_csv.exists():
                self._category_index = load_categories_index(default_csv)
            else:
                self._category_index = {}
        return self._category_index

    def get_categories_for_path(
        self, file_path: Path | None
    ) -> dict[str, dict[str, list]]:
        """Get category index for specific file path."""
        if file_path is None:
            return self.get_categories()
        return load_categories_index(file_path)

    def validate_category(
        self, category: str, category_index: dict[str, dict[str, list]] | None = None
    ) -> tuple[bool, bool, str | None]:
        """Validate if category exists or is a subcategory.

        Args:
            category: Category name to validate
            category_index: Optional pre-loaded category index

        Returns:
            Tuple of (is_valid_category, is_valid_subcategory, error_message)
        """
        if category_index is None:
            category_index = self.get_categories()

        is_category = category in category_index
        is_subcategory = any(
            category in subcats
            for subcats in category_index.values()
            if isinstance(subcats, dict)
        )

        if is_category or is_subcategory:
            return True, is_subcategory, None

        valid_cats = ", ".join(sorted(category_index.keys()))
        return (
            False,
            False,
            f"Kategoria '{category}' nie istnieje. Dostępne kategorie: {valid_cats}",
        )

    def validate_subcategory(
        self,
        subcategory: str,
        category: str | None,
        category_index: dict[str, dict[str, list]] | None = None,
    ) -> tuple[bool, str | None]:
        """Validate if subcategory exists.

        Args:
            subcategory: Subcategory to validate
            category: Parent category (optional)
            category_index: Optional pre-loaded category index

        Returns:
            Tuple of (is_valid, error_message)
        """
        if category_index is None:
            category_index = self.get_categories()

        if category and category in category_index:
            valid_subcats = category_index.get(category, {})
            if subcategory not in valid_subcats:
                valid_subcat_list = ", ".join(sorted(valid_subcats.keys()))
                return (
                    False,
                    f"Podkategoria '{subcategory}' nie istnieje w kategorii '{category}'. Dostępne podkategorie: {valid_subcat_list}",
                )
            return True, None

        valid_cats = list(category_index.keys())
        return (
            False,
            f"Podkategoria '{subcategory}' nie istnieje. Dostępne kategorie: {', '.join(sorted(valid_cats))}",
        )

    def group_hierarchical(
        self, entries: list[Entry] | None = None
    ) -> dict[tuple[str | None, ...], list[Entry]]:
        """Group entries by category/subcategory hierarchy.

        Args:
            entries: Optional entries to group (uses all if None)

        Returns:
            Dict mapping (category, sub1, sub2, sub3, sub4) to list of entries
        """
        if entries is None:
            entries = self.entries

        grouped: dict[tuple[str | None, ...], list[Entry]] = {}
        for entry in entries:
            key = (
                entry.category or None,
                entry.subcategory1 or None,
                entry.subcategory2 or None,
                entry.subcategory3 or None,
                entry.subcategory4 or None,
            )
            if key not in grouped:
                grouped[key] = []
            grouped[key].append(entry)
        return grouped


def parse_category(category: str | None) -> tuple[str | None, str | None]:
    """Parse category string that may contain category/subcategory path.

    Supports:
    - "Mods" -> category="Mods", subcategory=None
    - "Mods/Warframe" -> category="Mods", subcategory="Warframe"
    - "Warframe/Core" -> category=None, subcategory="Warframe/Core" (multiple)

    Args:
        category: Category string to parse

    Returns:
        Tuple of (category, subcategory)
    """
    if not category:
        return None, None
    if "/" in category:
        parts = category.split("/", 1)
        cat, sub = parts[0], parts[1]
        if cat.lower() in KNOWN_CATEGORIES:
            return cat, sub
        else:
            return None, category
    return category, None


def get_service() -> DictionaryService:
    """Get the default dictionary service instance."""
    return DictionaryService()
