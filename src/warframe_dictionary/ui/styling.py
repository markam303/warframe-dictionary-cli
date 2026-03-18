"""Shared UI styling for CLI and TUI."""

from typing import Any


banner = """
      ▖  ▖    ▐▘         
      ▌▞▖▌▀▌▛▘▜▘▛▘▀▌▛▛▌█▌
      ▛ ▝▌█▌▌ ▐ ▌ █▌▌▌▌▙▖
                       
      ▄ ▘  ▗ ▘           
      ▌▌▌▛▘▜▘▌▛▌▛▌▀▌▛▘▌▌ 
      ▙▘▌▙▖▐▖▌▙▌▌▌█▌▌ ▙▌ 
                      ▄▌
"""


class Colors:
    """ANSI color codes for terminal output."""

    RESET = "\033[0m"
    BOLD = "\033[1m"
    CYAN = "\033[36m"
    MAGENTA = "\033[35m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    RED = "\033[31m"
    BRIGHT = "\033[37m"
    GRAY = "\033[90m"
    WHITE = "\033[97m"


LEVEL_COLORS = [Colors.CYAN, Colors.MAGENTA, Colors.BLUE, Colors.RED, Colors.YELLOW]
LEVEL_SEPARATORS = ["━━━━", "──", "····", "▬▬▬▬", "±±±±"]
LEVEL_INDENTS = ["", "  ", "    ", "      ", "        "]


BOX_TOP_LEFT = "┌"
BOX_TOP_RIGHT = "┐"
BOX_BOTTOM_LEFT = "└"
BOX_BOTTOM_RIGHT = "┘"
BOX_HORIZONTAL = "─"
BOX_VERTICAL = "│"


COLOR_SCHEMES = {
    "default": {
        "primary": Colors.CYAN,
        "secondary": Colors.MAGENTA,
        "tertiary": Colors.BLUE,
        "accent": Colors.RED,
        "highlight": Colors.YELLOW,
        "muted": Colors.GRAY,
    },
    "high_contrast": {
        "primary": Colors.BRIGHT,
        "secondary": Colors.BRIGHT,
        "tertiary": Colors.BRIGHT,
        "accent": Colors.BRIGHT,
        "highlight": Colors.BRIGHT,
        "muted": Colors.WHITE,
    },
    "monochrome": {
        "primary": Colors.BRIGHT,
        "secondary": Colors.WHITE,
        "tertiary": Colors.GRAY,
        "accent": Colors.WHITE,
        "highlight": Colors.BRIGHT,
        "muted": Colors.GRAY,
    },
    "pastel": {
        "primary": "\033[38;5;213m",
        "secondary": "\033[38;5;119m",
        "tertiary": "\033[38;5;117m",
        "accent": "\033[38;5;210m",
        "highlight": "\033[38;5;228m",
        "muted": "\033[38;5;245m",
    },
    "solarized": {
        "primary": "\033[38;5;33m",
        "secondary": "\033[38;5;166m",
        "tertiary": "\033[38;5;64m",
        "accent": "\033[38;5;160m",
        "highlight": "\033[38;5;136m",
        "muted": "\033[38;5;240m",
    },
    "nord": {
        "primary": "\033[38;5;111m",
        "secondary": "\033[38;5;139m",
        "tertiary": "\033[38;5;109m",
        "accent": "\033[38;5;167m",
        "highlight": "\033[38;5;221m",
        "muted": "\033[38;5;245m",
    },
    "dracula": {
        "primary": "\033[38;5;141m",
        "secondary": "\033[38;5;139m",
        "tertiary": "\033[38;5;80m",
        "accent": "\033[38;5;197m",
        "highlight": "\033[38;5;226m",
        "muted": "\033[38;5;243m",
    },
    "gruvbox": {
        "primary": "\033[38;5;142m",
        "secondary": "\033[38;5;214m",
        "tertiary": "\033[38;5;107m",
        "accent": "\033[38;5;167m",
        "highlight": "\033[38;5;228m",
        "muted": "\033[38;5;244m",
    },
}


def get_color(scheme_name: str, key: str) -> str:
    """Get color from scheme, returns empty string if scheme is 'none'."""
    if scheme_name == "none":
        return ""
    return COLOR_SCHEMES.get(scheme_name, COLOR_SCHEMES["default"]).get(key, "")


def colorize(text: str, color: str, use_color: bool = True) -> str:
    """Apply color to text if colors are enabled."""
    if not use_color:
        return text
    return f"{color}{text}{Colors.RESET}"
