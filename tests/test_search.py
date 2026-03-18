"""Tests for search module."""

import pytest

from warframe_dictionary.models import Entry
from warframe_dictionary.search.search import (
    group_hierarchical,
    search,
    search_exact,
    search_partial,
)


@pytest.fixture
def sample_entries():
    """Create sample Entry objects for testing."""
    return [
        Entry(
            english_name="Vitality",
            polish_name="Żywotność",
            importance=5,
            category="Mods",
            subcategory1="Warframe",
            subcategory2="Core",
        ),
        Entry(
            english_name="Continuity",
            polish_name="Ciągłość",
            importance=4,
            category="Mods",
            subcategory1="Warframe",
            subcategory2="Core",
        ),
        Entry(
            english_name="Rolling Guard",
            polish_name="Garda Uniku",
            importance=5,
            category="Mods",
            subcategory1="Warframe",
            subcategory2="Core",
        ),
        Entry(
            english_name="Serration",
            polish_name="Ząbkowanie",
            importance=5,
            category="Mods",
            subcategory1="Primary",
            subcategory2="Rifle",
        ),
    ]


def test_search_exact_found(sample_entries):
    """Test exact search finds matching entry."""
    result = search_exact(sample_entries, "Vitality")
    assert result is not None
    assert result.polish_name == "Żywotność"


def test_search_exact_case_insensitive(sample_entries):
    """Test exact search is case-insensitive."""
    result = search_exact(sample_entries, "vitality")
    assert result is not None
    assert result.polish_name == "Żywotność"


def test_search_exact_not_found(sample_entries):
    """Test exact search returns None when not found."""
    result = search_exact(sample_entries, "NotExist")
    assert result is None


def test_search_partial(sample_entries):
    """Test partial search returns matching entries."""
    results = search_partial(sample_entries, "ity")
    assert len(results) == 2
    names = [e.english_name for e in results]
    assert "Vitality" in names
    assert "Continuity" in names


def test_search_partial_case_insensitive(sample_entries):
    """Test partial search is case-insensitive."""
    results = search_partial(sample_entries, "VITAL")
    assert len(results) == 1
    assert results[0].english_name == "Vitality"


def test_search_partial_limit(sample_entries):
    """Test partial search respects limit."""
    results = search_partial(sample_entries, "i", limit=2)
    assert len(results) <= 2


def test_search_exact_match(sample_entries):
    """Test search returns exact match when found."""
    result = search(sample_entries, "Vitality")
    assert isinstance(result, Entry)
    assert result.polish_name == "Żywotność"


def test_search_partial_match(sample_entries):
    """Test search returns partial matches when no exact match."""
    result = search(sample_entries, "Guard")
    assert isinstance(result, list)
    assert len(result) == 1
    assert result[0].english_name == "Rolling Guard"


def test_search_no_match(sample_entries):
    """Test search returns None when nothing matches."""
    result = search(sample_entries, "xyz123")
    assert result is None


def test_group_hierarchical(sample_entries):
    """Test hierarchical grouping of entries."""
    grouped = group_hierarchical(sample_entries)

    # Check that entries are grouped correctly
    keys = list(grouped.keys())
    assert ("Mods", "Warframe", "Core", None, None) in keys
    assert ("Mods", "Primary", "Rifle", None, None) in keys

    # Check that entries are in correct groups
    core_entries = grouped[("Mods", "Warframe", "Core", None, None)]
    assert len(core_entries) == 3  # Vitality, Continuity, Rolling Guard

    rifle_entries = grouped[("Mods", "Primary", "Rifle", None, None)]
    assert len(rifle_entries) == 1  # Serration


def test_search_partial_sort_by_importance(sample_entries):
    """Test partial search results are sorted by importance."""
    results = search_partial(
        sample_entries, "y"
    )  # matches Continuity, Vulnerability (not in set), etc.
    # Should be sorted by importance descending
    for i in range(len(results) - 1):
        imp1 = results[i].importance or 0
        imp2 = results[i + 1].importance or 0
        assert imp1 >= imp2
