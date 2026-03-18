## ADDED Requirements
### Requirement: Browse Command
The CLI SHALL provide a browse command to filter and list dictionary items.

#### Scenario: Browse by importance only
- **WHEN** user runs `wfdt browse -i 5`
- **THEN** all items with importance 5 are displayed

#### Scenario: Browse by importance and category
- **WHEN** user runs `wfdt browse -i 5 -c Mods`
- **THEN** all Mods items with importance 5 are displayed, grouped by subcategory

#### Scenario: Browse by importance and subcategory
- **WHEN** user runs `wfdt browse -i 5 -s Warframe`
- **THEN** all Warframe subcategory items with importance 5 are displayed

#### Scenario: Browse no results
- **WHEN** user runs `wfdt browse -i 5 -c Nonexistent`
- **THEN** "Brak wyników" message is displayed
