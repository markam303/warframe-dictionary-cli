# Change: Add Core Tests

## Why
Code review found significant test coverage gaps:
- No tests for CLI main() function
- No tests for TUI app initialization
- No tests for error cases (missing file, invalid config)
- No tests for category parsing with / paths

## What Changes
- Add tests/test_cli.py with CLI main tests
- Add tests/test_tui.py with TUI initialization tests
- Add tests for error scenarios

## Impact
- New files: tests/test_cli.py, tests/test_tui.py
- Modified: existing test files as needed
- No breaking changes

## Breaking Changes
- NONE
