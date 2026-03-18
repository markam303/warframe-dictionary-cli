"""Data models for Warframe Dictionary."""

from dataclasses import dataclass
from typing import Any


@dataclass
class Entry:
    """Canonical entry schema for Warframe dictionary."""

    english_name: str
    polish_name: str
    importance: int | None = None
    description: str = ""
    notes: str = ""
    category: str = ""
    subcategory1: str = ""
    subcategory2: str = ""
    subcategory3: str = ""
    subcategory4: str = ""

    @property
    def subcategories(self) -> list[str]:
        """Get all non-empty subcategories as a list."""
        result = []
        for subcat in [
            self.subcategory1,
            self.subcategory2,
            self.subcategory3,
            self.subcategory4,
        ]:
            if subcat:
                result.append(subcat)
        return result

    @property
    def primary_subcategory(self) -> str:
        """Get the first non-empty subcategory."""
        return self.subcategory1 or ""

    def to_dict(self) -> dict[str, Any]:
        """Convert entry to dictionary for compatibility."""
        return {
            "english_name": self.english_name,
            "polish_name": self.polish_name,
            "importance": self.importance,
            "description": self.description,
            "notes": self.notes,
            "category": self.category,
            "subcategory1": self.subcategory1,
            "subcategory2": self.subcategory2,
            "subcategory3": self.subcategory3,
            "subcategory4": self.subcategory4,
        }
