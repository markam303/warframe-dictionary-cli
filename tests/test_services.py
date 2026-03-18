"""Tests for core services module."""

import pytest

from warframe_dictionary.models import Entry
from warframe_dictionary.core.services import DictionaryService, parse_category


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
        Entry(
            english_name="Hornet Strike",
            polish_name="Użądlenie",
            importance=4,
            category="Mods",
            subcategory1="Primary",
            subcategory2="Pistol",
        ),
    ]


class TestSearch:
    """Tests for search functionality."""

    def test_search_exact_found(self, sample_entries):
        """Test exact search finds matching entry."""
        service = DictionaryService(sample_entries)
        result = service.search_exact("Vitality")
        assert result is not None
        assert result.polish_name == "Żywotność"

    def test_search_exact_case_insensitive(self, sample_entries):
        """Test exact search is case-insensitive."""
        service = DictionaryService(sample_entries)
        result = service.search_exact("vitality")
        assert result is not None
        assert result.polish_name == "Żywotność"

    def test_search_exact_not_found(self, sample_entries):
        """Test exact search returns None when not found."""
        service = DictionaryService(sample_entries)
        result = service.search_exact("NotExist")
        assert result is None

    def test_search_partial(self, sample_entries):
        """Test partial search returns matching entries."""
        service = DictionaryService(sample_entries)
        results = service.search_partial("ity")
        assert len(results) == 2
        names = [e.english_name for e in results]
        assert "Vitality" in names
        assert "Continuity" in names

    def test_search_partial_case_insensitive(self, sample_entries):
        """Test partial search is case-insensitive."""
        service = DictionaryService(sample_entries)
        results = service.search_partial("VITAL")
        assert len(results) == 1
        assert results[0].english_name == "Vitality"

    def test_search_partial_limit(self, sample_entries):
        """Test partial search respects limit."""
        service = DictionaryService(sample_entries)
        results = service.search_partial("i", limit=2)
        assert len(results) <= 2

    def test_search_returns_exact_before_partial(self, sample_entries):
        """Test search returns exact match before partial matches."""
        service = DictionaryService(sample_entries)
        result = service.search("Vitality")
        assert isinstance(result, Entry)
        assert result.english_name == "Vitality"

    def test_search_partial_match(self, sample_entries):
        """Test search returns partial matches when no exact match."""
        service = DictionaryService(sample_entries)
        result = service.search("Guard")
        assert isinstance(result, list)
        assert len(result) == 1
        assert result[0].english_name == "Rolling Guard"

    def test_search_no_match(self, sample_entries):
        """Test search returns None when nothing matches."""
        service = DictionaryService(sample_entries)
        result = service.search("xyz123")
        assert result is None


class TestBrowse:
    """Tests for browse/filter functionality."""

    def test_browse_with_importance(self, sample_entries):
        """Test browse filters by importance."""
        service = DictionaryService(sample_entries)
        results = service.browse(importance=5)
        assert all(e.importance == 5 for e in results)

    def test_browse_with_category(self, sample_entries):
        """Test browse filters by category."""
        service = DictionaryService(sample_entries)
        results = service.browse(category="Mods")
        assert all(e.category == "Mods" for e in results)

    def test_browse_with_subcategory(self, sample_entries):
        """Test browse filters by subcategory."""
        service = DictionaryService(sample_entries)
        results = service.browse(subcategory="Warframe")
        assert all("Warframe" in e.subcategories for e in results)

    def test_browse_with_subcategory_path(self, sample_entries):
        """Test browse filters by subcategory path."""
        service = DictionaryService(sample_entries)
        results = service.browse(subcategory="Warframe/Core")
        for e in results:
            assert "warframe" in [s.lower() for s in e.subcategories]
            assert "core" in [s.lower() for s in e.subcategories]

    def test_browse_with_multiple_filters(self, sample_entries):
        """Test browse with multiple filters."""
        service = DictionaryService(sample_entries)
        results = service.browse(importance=5, category="Mods")
        assert all(e.importance == 5 and e.category == "Mods" for e in results)

    def test_browse_no_results(self, sample_entries):
        """Test browse returns empty list when no matches."""
        service = DictionaryService(sample_entries)
        results = service.browse(importance=1)
        assert len(results) == 0


class TestValidation:
    """Tests for category validation."""

    def test_validate_category_valid(self, sample_entries):
        """Test validation of valid category."""
        service = DictionaryService(sample_entries)
        service._category_index = {
            "Mods": {"Warframe": [], "Primary": []},
            "Resources": {},
        }
        is_valid, is_subcategory, error = service.validate_category("Mods")
        assert is_valid is True
        assert is_subcategory is False
        assert error is None

    def test_validate_category_valid_subcategory(self, sample_entries):
        """Test validation of valid subcategory."""
        service = DictionaryService(sample_entries)
        service._category_index = {
            "Mods": {"Warframe": [], "Primary": []},
        }
        is_valid, is_subcategory, error = service.validate_category("Warframe")
        assert is_valid is True
        assert is_subcategory is True

    def test_validate_category_invalid(self, sample_entries):
        """Test validation of invalid category."""
        service = DictionaryService(sample_entries)
        service._category_index = {
            "Mods": {"Warframe": []},
        }
        is_valid, is_subcategory, error = service.validate_category("Invalid")
        assert is_valid is False


class TestGroupHierarchical:
    """Tests for hierarchical grouping."""

    def test_group_hierarchical(self, sample_entries):
        """Test hierarchical grouping of entries."""
        service = DictionaryService(sample_entries)
        grouped = service.group_hierarchical(sample_entries)

        keys = list(grouped.keys())
        assert ("Mods", "Warframe", "Core", None, None) in keys
        assert ("Mods", "Primary", "Rifle", None, None) in keys

        core_entries = grouped[("Mods", "Warframe", "Core", None, None)]
        assert len(core_entries) == 3

    def test_group_hierarchical_empty(self):
        """Test hierarchical grouping with empty list."""
        service = DictionaryService([])
        grouped = service.group_hierarchical([])
        assert grouped == {}


class TestParseCategory:
    """Tests for category parsing."""

    def test_parse_category_simple(self):
        """Test parsing simple category."""
        cat, sub = parse_category("Mods")
        assert cat == "Mods"
        assert sub is None

    def test_parse_category_with_subcategory(self):
        """Test parsing category with subcategory."""
        cat, sub = parse_category("Mods/Warframe")
        assert cat == "Mods"
        assert sub == "Warframe"

    def test_parse_category_deep_path(self):
        """Test parsing deep category path."""
        cat, sub = parse_category("Mods/Warframe/Core")
        assert cat == "Mods"
        assert sub == "Warframe/Core"

    def test_parse_category_none(self):
        """Test parsing None category."""
        cat, sub = parse_category(None)
        assert cat is None
        assert sub is None
