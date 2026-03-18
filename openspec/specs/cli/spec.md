# cli Specification

## Purpose
TBD - created by archiving change rename-cli-command. Update Purpose after archive.
## Requirements
### Requirement: CLI Command Name
The CLI command SHALL be named `wfdt`.

#### Scenario: User runs wfdt command
- **WHEN** user runs `wfdt <word>`
- **THEN** the dictionary searches for the word

#### Scenario: User runs old wf-dict command
- **WHEN** user runs `wf-dict <word>`
- **THEN** the command is not found (deprecated)

### Requirement: CLI Help Output Language
The CLI --help output SHALL be displayed in Polish.

#### Scenario: User requests help
- **WHEN** user runs `wfdt --help`
- **THEN** the help text is displayed in Polish

