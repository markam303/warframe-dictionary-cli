# Change: Rename CLI command from 'wf-dict' to 'wfdt'

## Why
The current CLI command name `wf-dict` uses a hyphen. Shorter, simpler command names are more convenient for users to type. Renaming to `wfdt` provides a cleaner, quicker command.

## What Changes
- Update CLI entry point in pyproject.toml from `wf-dict` to `wfdt`
- Update README.md to reference new command name

## Impact
- Affected files: pyproject.toml, README.md
- User-facing: CLI command changed
