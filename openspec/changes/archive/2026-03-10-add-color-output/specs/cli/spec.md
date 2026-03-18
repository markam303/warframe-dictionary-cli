## ADDED Requirements
### Requirement: Colored Output
The CLI SHALL display output with colors for better readability.

#### Scenario: Browse with default colors
- **WHEN** user runs `wfdt browse -i 5`
- **THEN** output displays with colored headers, translations, and tier indicators

#### Scenario: Disable colors
- **WHEN** user runs `wfdt browse -i 5 --no-color`
- **THEN** output displays without any colors
