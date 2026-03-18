"""Dictionary loader - unified interface for CSV only."""

from pathlib import Path
from typing import Any

from .csv_loader import load_categories_index, load_entries
from ..core.constants import DEFAULT_DICT_CSV, DEFAULT_DICT_PATH
from ..models import Entry


def load_dictionary(file_path: Path) -> list[Entry]:
    """Load dictionary from CSV file.

    Args:
        file_path: Path to dictionary CSV file.

    Returns:
        List of Entry objects.

    Raises:
        FileNotFoundError: If file doesn't exist
        ValueError: If file has no valid entries
    """
    return load_entries(file_path)


def load_category_index(file_path: Path | None) -> dict[str, dict[str, list]]:
    """Load category/subcategory index from CSV file.

    Args:
        file_path: Path to dictionary CSV file, or None for default path.

    Returns:
        Dict mapping category -> subcategory -> [].
    """
    if file_path is None:
        default_path = DEFAULT_DICT_PATH / DEFAULT_DICT_CSV
        if default_path.exists():
            file_path = default_path

    if not file_path:
        return {}

    return load_categories_index(file_path)
