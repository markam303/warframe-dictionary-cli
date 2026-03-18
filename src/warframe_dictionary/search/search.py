"""Search functionality for dictionary lookup."""

from ..models import Entry


def search_exact(entries: list[Entry], term: str) -> Entry | None:
    """Search for exact term match (case-insensitive).

    Args:
        entries: List of Entry objects.
        term: Search term.

    Returns:
        Entry if found, None otherwise.
    """
    term_lower = term.lower()
    for entry in entries:
        if entry.english_name.lower() == term_lower:
            return entry
    return None


def search_partial(entries: list[Entry], term: str, limit: int = 10) -> list[Entry]:
    """Search for partial term matches (case-insensitive).

    Args:
        entries: List of Entry objects.
        term: Search term.
        limit: Maximum number of results.

    Returns:
        List of matching Entries sorted by importance.
    """
    term_lower = term.lower()
    matches = [e for e in entries if term_lower in e.english_name.lower()]
    matches.sort(
        key=lambda x: x.importance if x.importance is not None else 0, reverse=True
    )
    return matches[:limit]


def search(entries: list[Entry], term: str) -> Entry | list[Entry] | None:
    """Search dictionary for term.

    First attempts exact match, then falls back to partial matches.

    Args:
        entries: List of Entry objects.
        term: Search term.

    Returns:
        Exact match Entry, list of partial matches, or None.
    """
    exact = search_exact(entries, term)
    if exact:
        return exact

    partial = search_partial(entries, term)
    if partial:
        return partial

    return None


def group_hierarchical(
    entries: list[Entry],
) -> dict[tuple[str | None, ...], list[Entry]]:
    """Group items by category, subcategory1, subcategory2, subcategory3, subcategory4.

    Args:
        entries: List of Entry objects.

    Returns:
        Dict mapping (category, sub1, sub2, sub3, sub4) to list of entries.
    """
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
