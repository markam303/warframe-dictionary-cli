## MODIFIED Requirements
### Requirement: Unified Output Style
All CLI outputs SHALL use consistent colors and formatting.

#### Scenario: Categories command with colors
- **WHEN** user runs `wfdt categories`
- **THEN** output displays with colored headers and bullets

#### Scenario: Partial search results with colors
- **WHEN** user runs `wfdt search Guard` (partial match)
- **THEN** suggestions display with colored terms and translations
