"""Central constants for Warframe Dictionary."""

from pathlib import Path

DEFAULT_DICT_PATH = Path(__file__).parent.parent.parent.parent / "dictionaries"
DEFAULT_DICT_CSV = "warframe_dictionary_final_fixed_phase136.csv"

KNOWN_CATEGORIES = frozenset(
    [
        "mods",
        "resources_and_currencies",
        "relics_and_void",
        "combat_mechanics",
        "ui_and_foundry",
    ]
)

MAX_SUBCATEGORY_LEVELS = 5
