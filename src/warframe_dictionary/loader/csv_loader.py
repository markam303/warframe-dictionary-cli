"""CSV dictionary loader with strict validation."""

import csv
import logging
from pathlib import Path
from typing import Any

from ..models import Entry

logger = logging.getLogger(__name__)

REQUIRED_FIELDS = ["English Name", "Polish Name"]
CSV_FIELD_MAP = {
    "English Name": "english_name",
    "Polish Name": "polish_name",
    "Importance": "importance",
    "Description": "description",
    "Notes": "notes",
    "Category": "category",
    "Subcategory 1": "subcategory1",
    "Subcategory 2": "subcategory2",
    "Subcategory 3": "subcategory3",
    "Subcategory 4": "subcategory4",
}


def validate_row(row: dict[str, str], row_num: int) -> tuple[bool, str | None]:
    """Validate a single CSV row.

    Only english_name and polish_name are required.
    Other fields have defaults.

    Args:
        row: CSV row as dictionary
        row_num: Row number for error reporting

    Returns:
        Tuple of (is_valid, error_message)
    """
    for field in REQUIRED_FIELDS:
        value = row.get(field, "").strip()
        if not value:
            return False, f"Row {row_num}: Missing required field '{field}'"

    importance_str = row.get("Importance", "").strip()
    if importance_str:
        try:
            importance = int(importance_str)
            if not (1 <= importance <= 5):
                logger.warning(
                    f"Row {row_num}: Importance must be 1-5, got {importance}. Using default 1."
                )
        except ValueError:
            logger.warning(
                f"Row {row_num}: Invalid importance value '{importance_str}'. Using default 1."
            )

    return True, None


def parse_row(row: dict[str, str]) -> Entry:
    """Parse CSV row into Entry object.

    Args:
        row: CSV row as dictionary

    Returns:
        Entry object
    """
    importance: int | None = None
    importance_str = row.get("Importance", "").strip()
    if importance_str:
        try:
            importance = int(importance_str)
        except (ValueError, TypeError):
            pass

    return Entry(
        english_name=row.get("English Name", "").strip() or "",
        polish_name=row.get("Polish Name", "").strip() or "",
        importance=importance,
        description=row.get("Description", "").strip()
        if row.get("Description")
        else "",
        notes=row.get("Notes", "").strip() if row.get("Notes") else "",
        category=row.get("Category", "").strip() if row.get("Category") else "",
        subcategory1=row.get("Subcategory 1", "").strip()
        if row.get("Subcategory 1")
        else "",
        subcategory2=row.get("Subcategory 2", "").strip()
        if row.get("Subcategory 2")
        else "",
        subcategory3=row.get("Subcategory 3", "").strip()
        if row.get("Subcategory 3")
        else "",
        subcategory4=row.get("Subcategory 4", "").strip()
        if row.get("Subcategory 4")
        else "",
    )


def load_entries(file_path: Path) -> list[Entry]:
    """Load dictionary entries from CSV file with strict validation.

    Args:
        file_path: Path to CSV dictionary file.

    Returns:
        List of Entry objects.

    Raises:
        FileNotFoundError: If file doesn't exist
        ValueError: If file has no valid rows
    """
    if not file_path.exists():
        raise FileNotFoundError(f"Dictionary file not found: {file_path}")

    entries: list[Entry] = []
    skipped = 0

    with open(file_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row_num, row in enumerate(reader, start=2):
            is_valid, error_msg = validate_row(row, row_num)
            if not is_valid:
                logger.warning(error_msg)
                skipped += 1
                continue

            entry = parse_row(row)
            entries.append(entry)

    if not entries:
        raise ValueError(f"No valid entries found in {file_path}")

    if skipped > 0:
        logger.info(f"Skipped {skipped} invalid rows")

    return entries


def load_categories_index(file_path: Path) -> dict[str, dict[str, list]]:
    """Load category/subcategory index from CSV file.

    Args:
        file_path: Path to CSV dictionary file.

    Returns:
        Dict mapping category -> subcategory -> [] (empty list placeholder).
        Returns empty dict if file doesn't exist or can't be read.
    """
    MAX_SUBCATEGORY_LEVELS = 5
    result: dict[str, dict[str, list]] = {}

    if not file_path.exists():
        return result

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                cat = row.get("Category", "").strip()
                if not cat:
                    continue
                if cat not in result:
                    result[cat] = {}
                for i in range(1, MAX_SUBCATEGORY_LEVELS):
                    subcat = row.get(f"Subcategory {i}", "").strip()
                    if subcat and subcat not in result[cat]:
                        result[cat][subcat] = []
    except Exception as e:
        logger.exception("Error loading categories index")

    return result
