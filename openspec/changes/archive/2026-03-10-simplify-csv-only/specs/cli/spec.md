## MODIFIED Requirements
### Requirement: CSV-Only Loading
The loader SHALL support only CSV format with strict validation.

#### Scenario: Load valid CSV
- **WHEN** CSV file with valid data is loaded
- **THEN** return list of Entry objects with all fields populated

#### Scenario: Load CSV with missing required fields
- **WHEN** CSV row missing 'english_name' or 'polish_name'
- **THEN** skip invalid row and log warning

#### Scenario: Load CSV with invalid importance
- **WHEN** Importance field is not a valid integer
- **THEN** use default value of 1, log warning

### Requirement: Canonical Entry Schema
All entries SHALL use Python-friendly field names.

#### Scenario: Entry fields
- **GIVEN** Entry has fields: english_name, polish_name, importance, description, notes, category, subcategory1, subcategory2, subcategory3, subcategory4
- **WHEN** entry is created
- **THEN** all fields are properly mapped from CSV columns
