## ADDED Requirements
### Requirement: Category Index Loading
The system SHALL provide a dedicated function for loading category/subcategory hierarchy from CSV files.

#### Scenario: Load category index
- **WHEN** load_categories_index() is called with a valid CSV file path
- **THEN** return a dict mapping category → subcategory → [] (empty list placeholder)

#### Scenario: Load category index with invalid path
- **WHEN** load_categories_index() is called with a non-existent file path
- **THEN** return empty dict without logging warnings

### Requirement: Unified Category Loading
The CLI SHALL use consolidated category loading functions instead of duplicating CSV parsing logic.

#### Scenario: Browse with category filter
- **WHEN** user runs `browse -c Mods`
- **THEN** use load_category_index() to validate category exists

#### Scenario: List categories
- **WHEN** user runs `categories`
- **THEN** use load_category_index() to display available categories
