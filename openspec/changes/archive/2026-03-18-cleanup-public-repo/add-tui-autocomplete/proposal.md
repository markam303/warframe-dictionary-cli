# Change: Add Auto-complete to TUI

## Why
Users may not know available commands or may want to complete partially typed terms. Auto-complete improves discoverability.

## What Changes
- Tab completion for commands (/search, /browse, /categories, etc.)
- Optional: Tab completion for known search terms
- Show available options when ambiguous

## Technical Implementation
- Use readline or custom implementation matching history
- Store known commands in a list
- Optionally integrate with dictionary terms for search completion

## Impact
- Modified: `tui/app.py`
- No breaking changes

## Breaking Changes
- NONE
