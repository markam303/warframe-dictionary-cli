## MODIFIED Requirements
### Requirement: Browse Command Category Filtering
The browse command SHALL support category and subcategory filtering.

#### Scenario: Browse with category only
- **WHEN** user runs `wfdt browse -c Mods`
- **THEN** all items from the Mods category are displayed

#### Scenario: Browse with subcategory only
- **WHEN** user runs `wfdt browse -s Warframe`
- **THEN** all items from Warframe subcategory (across all categories) are displayed

#### Scenario: Browse with both category and subcategory
- **WHEN** user runs `wfdt browse -c Mods -s Warframe`
- **THEN** items from Mods category, Warframe subcategory are displayed

#### Scenario: Browse with unified category/subcategory syntax
- **WHEN** user runs `wfdt browse -c Mods/Warframe`
- **THEN** items from Mods category, Warframe subcategory are displayed (same as above)

### Requirement: Categories Command
The CLI SHALL provide a categories command to list available categories.

#### Scenario: User lists categories
- **WHEN** user runs `wfdt categories`
- **THEN** all available categories and their subcategories are displayed

#### Scenario: User lists categories with custom dictionary
- **WHEN** user runs `wfdt categories -d custom_dictionary.json`
- **THEN** categories from the specified dictionary are displayed
