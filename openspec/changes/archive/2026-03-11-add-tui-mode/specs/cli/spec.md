## ADDED Requirements
### Requirement: TUI Mode
The CLI SHALL provide an interactive TUI mode for exploring the dictionary.

#### Scenario: Launch TUI mode
- **WHEN** user runs `wfdt --tui` or `wfdt -t`
- **THEN** launch interactive TUI shell
- **AND** display search/browse/categories screens

#### Scenario: TUI search
- **WHEN** user types search term in TUI
- **THEN** display live results as user types
- **AND** allow keyboard navigation through results

#### Scenario: TUI browse
- **WHEN** user navigates to Browse screen
- **THEN** show filter options (tier 1-5, categories)
- **AND** display hierarchical results

#### Scenario: TUI categories
- **WHEN** user navigates to Categories screen
- **THEN** show category tree with subcategories
- **AND** allow drilling into subcategories

### Requirement: CLI Backward Compatibility
The CLI SHALL maintain all existing commands without changes.

#### Scenario: CLI search command
- **WHEN** user runs `wfdt search <term>`
- **THEN** return search results exactly as before

#### Scenario: CLI browse command
- **WHEN** user runs `wfdt browse -i <tier> -c <category> -s <subcategory>`
- **THEN** return browse results exactly as before

#### Scenario: CLI categories command
- **WHEN** user runs `wfdt categories`
- **THEN** return category list exactly as before

## MODIFIED Requirements
### Requirement: Core Services
The system SHALL provide unified core services accessible by both CLI and TUI.

#### Scenario: Shared dictionary loading
- **WHEN** either CLI or TUI loads dictionary
- **THEN** use same load_dictionary() function
- **AND** same validation rules apply

#### Scenario: Shared search logic
- **WHEN** either CLI or TUI searches
- **THEN** use same search_exact() and search_partial() functions
- **AND** same sorting/importance rules apply
