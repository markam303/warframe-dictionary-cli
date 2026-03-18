# Change: Add Search History to TUI

## Why
Users often search for the same terms repeatedly. Adding command history with arrow key navigation (like terminal) improves UX significantly.

## What Changes
- Store search history in memory (list)
- Arrow Up: Navigate to previous command
- Arrow Down: Navigate to next command
- History persists during TUI session
- Maximum history size: 50 commands
- Store only search terms (non-command inputs)

## Technical Implementation
- Use Python's `readline` module for history support
- Alternative: custom implementation with pyreadline3 if cross-platform needed

## Impact
- Modified: `tui/app.py`
- No breaking changes

## Breaking Changes
- NONE
