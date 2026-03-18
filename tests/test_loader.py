"""Tests for loader module."""

import tempfile
from pathlib import Path

import pytest

from warframe_dictionary.loader.csv_loader import load_entries


@pytest.fixture
def csv_dict_sample():
    return [
        {
            "Category": "Mods",
            "English Name": "Vitality",
            "Polish Name": "Żywotność",
            "Importance": "5",
            "Description": "Increases maximum Health",
            "Notes": "verified",
            "Subcategory 1": "Warframe",
            "Subcategory 2": "Core",
        },
        {
            "Category": "Mods",
            "English Name": "Continuity",
            "Polish Name": "Ciągłość",
            "Importance": "4",
            "Description": "Increases Ability Duration",
            "Notes": "verified",
            "Subcategory 1": "Warframe",
            "Subcategory 2": "Core",
        },
    ]


def test_load_entries_valid_csv(csv_dict_sample):
    """Test loading valid CSV entries."""
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".csv", delete=False, encoding="utf-8"
    ) as f:
        f.write(
            "Category,English Name,Polish Name,Importance,Description,Notes,Subcategory 1,Subcategory 2,Subcategory 3,Subcategory 4\n"
        )
        for row in csv_dict_sample:
            f.write(
                f"{row['Category']},{row['English Name']},{row['Polish Name']},{row['Importance']},{row['Description']},{row['Notes']},{row['Subcategory 1']},{row['Subcategory 2']},,\n"
            )
        path = Path(f.name)

    try:
        result = load_entries(path)
        assert len(result) == 2
        assert result[0].english_name == "Vitality"
        assert result[0].polish_name == "Żywotność"
        assert result[0].importance == 5
        assert result[0].category == "Mods"
        assert result[0].subcategories == ["Warframe", "Core"]
    finally:
        path.unlink()


def test_load_entries_missing_required_fields():
    """Test that missing English Name raises ValueError."""
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".csv", delete=False, encoding="utf-8"
    ) as f:
        f.write("Category,English Name,Polish Name,Importance\n")
        f.write("Mods,,Żywotność,5\n")  # Missing English Name
        path = Path(f.name)

    try:
        with pytest.raises(ValueError):
            load_entries(path)
    finally:
        path.unlink()


def test_load_entries_importance_validation():
    """Test importance validation - invalid values default to None."""
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".csv", delete=False, encoding="utf-8"
    ) as f:
        f.write("Category,English Name,Polish Name,Importance\n")
        f.write("Mods,Test,TestPol,5\n")
        f.write("Mods,Test2,TestPol2,invalid\n")
        path = Path(f.name)

    try:
        result = load_entries(path)
        assert len(result) == 2
        assert result[0].importance == 5
        assert result[1].importance is None
    finally:
        path.unlink()


def test_load_entries_file_not_found():
    """Test error handling for missing file."""
    with pytest.raises(FileNotFoundError):
        load_entries(Path("/nonexistent/file.csv"))
