## ADDED Requirements
### Requirement: Category Validation
The CLI SHALL validate category values and provide informative error messages when an invalid category is specified.

#### Scenario: Invalid category
- **WHEN** user runs `browse -c InvalidCategory`
- **THEN** display error: "Błąd: Kategoria 'InvalidCategory' nie istnieje. Dostępne kategorie: Combat Mechanics, Mods, ..."

### Requirement: Subcategory Validation
The CLI SHALL validate subcategory values and provide informative error messages when an invalid subcategory is specified.

#### Scenario: Invalid subcategory with category
- **WHEN** user runs `browse -c Mods -s InvalidSubcategory`
- **THEN** display error: "Błąd: Podkategoria 'InvalidSubcategory' nie istnieje w kategorii 'Mods'. Dostępne podkategorie: Archgun, Archmelee, ..."

#### Scenario: Invalid subcategory without category
- **WHEN** user runs `browse -s InvalidSubcategory`
- **THEN** display error: "Błąd: Podkategoria 'InvalidSubcategory' nie istnieje. Dostępne kategorie: Combat Mechanics, Mods, ..."

### Requirement: Clean Error Output
The CLI SHALL display clean error messages without logging output when dictionary file is not found.

#### Scenario: Categories command with invalid path
- **WHEN** user runs `categories -d /nonexistent/path.csv`
- **THEN** display only: "Błąd: Nie znaleziono słownika. Umieść plik .csv w katalogu dictionaries/."
- **AND** NOT display logging warnings
