## MODIFIED Requirements
### Requirement: Browse Command Output
The browse command SHALL display results grouped by subcategory with headers.

#### Scenario: Browse with importance only
- **WHEN** user runs `wfdt browse -i 5`
- **THEN** results are displayed grouped by subcategory with headers like `━━━ [Warframe] (11) ━━━`

#### Scenario: Browse with category filter
- **WHEN** user runs `wfdt browse -i 5 -c Mods`
- **THEN** results are displayed grouped by subcategory with headers (same as above)

#### Scenario: Browse with different category
- **WHEN** user runs `wfdt browse -i 5 -c Resources_And_Currencies`
- **THEN** results from that category are displayed grouped by subcategory

### Requirement: Category Listing
The CLI SHALL provide a way for users to know available categories.

#### Scenario: User wants to know categories
- **WHEN** user consults documentation or runs help
- **THEN** they can see available categories: Mods, Resources_And_Currencies, Relics_And_Void, Combat_Mechanics, UI_And_Foundry
