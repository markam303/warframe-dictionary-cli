## MODIFIED Requirements
### Requirement: CLI Output Format
The CLI output SHALL display category hierarchy and item descriptions when available.

#### Scenario: Exact match with subcategory
- **WHEN** user searches for "Vitality"
- **THEN** output shows "[Mods][Warframe]" format

#### Scenario: Result with description
- **WHEN** user searches for term that has description
- **THEN** output includes the English description

#### Scenario: Partial match output
- **WHEN** user searches with partial match
- **THEN** results show category hierarchy
