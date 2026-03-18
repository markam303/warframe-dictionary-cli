## ADDED Requirements
### Requirement: CLI Command Name
The CLI command SHALL be named `wfdt`.

#### Scenario: User runs wfdt command
- **WHEN** user runs `wfdt <word>`
- **THEN** the dictionary searches for the word

#### Scenario: User runs old wf-dict command
- **WHEN** user runs `wf-dict <word>`
- **THEN** the command is not found (deprecated)
