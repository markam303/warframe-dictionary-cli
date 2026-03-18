"""Tests for CLI main function."""

import sys
from io import StringIO
from pathlib import Path
from unittest.mock import patch

import pytest


class TestCLI:
    """Test CLI main function."""

    def test_cli_help(self):
        """Test CLI help output."""
        from warframe_dictionary.cli.main import main

        with patch.object(sys, "argv", ["wfdt", "--help"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                result = main()
                assert result == 0
                assert "usage:" in mock_stdout.getvalue().lower()

    def test_cli_no_args(self):
        """Test CLI with no arguments shows help."""
        from warframe_dictionary.cli.main import main

        with patch.object(sys, "argv", ["wfdt"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                result = main()
                assert result == 0
                assert "usage:" in mock_stdout.getvalue().lower()

    def test_cli_search_no_word(self):
        """Test CLI search without word shows error."""
        from warframe_dictionary.cli.main import main

        with patch.object(sys, "argv", ["wfdt", "search"]):
            with patch("sys.stderr", new_callable=StringIO) as mock_stderr:
                result = main()
                assert result == 1
                assert "Błąd" in mock_stderr.getvalue()

    def test_cli_browse_no_filters(self):
        """Test CLI browse without filters shows error."""
        from warframe_dictionary.cli.main import main

        with patch.object(sys, "argv", ["wfdt", "browse"]):
            with patch("sys.stderr", new_callable=StringIO) as mock_stderr:
                result = main()
                assert result == 1
                assert "Błąd" in mock_stderr.getvalue()
