"""Tests for TUI application."""

from unittest.mock import MagicMock, patch


class TestTUI:
    """Test TUI application."""

    def test_tui_app_init(self):
        """Test TUI app initializes correctly."""
        from warframe_dictionary.tui.app import TUIApp

        with patch("warframe_dictionary.tui.app.load_config") as mock_config:
            mock_config.return_value = {"color_scheme": "default"}
            app = TUIApp()
            assert app.color_scheme == "default"
            assert app.current_screen == "search"

    def test_tui_load_config_default(self):
        """Test config loading returns defaults when file doesn't exist."""
        with patch("pathlib.Path.exists", return_value=False):
            from warframe_dictionary.tui.app import load_config

            config = load_config()
            assert config == {"color_scheme": "default"}

    def test_tui_save_config(self):
        """Test config saving works."""
        with patch("pathlib.Path.mkdir"):
            with patch("builtins.open", MagicMock()):
                with patch("json.dump"):
                    from warframe_dictionary.tui.app import save_config

                    save_config({"color_scheme": "monochrome"})

    def test_tui_invalid_color_scheme(self):
        """Test invalid color scheme in config defaults to 'default'."""
        with patch("pathlib.Path.exists", return_value=True):
            with patch("builtins.open", MagicMock()):
                with patch(
                    "json.load", return_value={"color_scheme": "invalid_scheme"}
                ):
                    from warframe_dictionary.tui.app import load_config

                    config = load_config()
                    assert config["color_scheme"] == "default"

    def test_tui_colorize_no_scheme(self):
        """Test colorize with 'none' scheme returns plain text."""
        from warframe_dictionary.tui.app import TUIApp

        with patch("warframe_dictionary.tui.app.load_config") as mock_config:
            mock_config.return_value = {"color_scheme": "none"}
            app = TUIApp()
            result = app._colorize("test", "primary")
            assert result == "test"
