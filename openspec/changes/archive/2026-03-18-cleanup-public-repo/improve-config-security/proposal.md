# Change: Improve Config Security

## Why
Code review identified potential security issues with config file handling:
- No validation that config file stays within expected directory
- No validation of config values before saving
- Potential for path traversal if malicious symlink exists

## What Changes
- Add validation that config stays within .wfdt directory
- Validate color_scheme value before saving
- Add error handling for config file issues

## Impact
- Modified: tui/app.py
- No breaking changes

## Breaking Changes
- NONE
