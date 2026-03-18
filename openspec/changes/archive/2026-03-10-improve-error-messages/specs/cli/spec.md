## MODIFIED Requirements
### Requirement: Error Messages
The CLI SHALL provide informative error messages that help users understand and fix issues.

#### Scenario: Dictionary file not found
- **WHEN** user specifies a dictionary file that doesn't exist
- **THEN** display error: "Błąd: Nie znaleziono pliku słownikowego: [path]. Sprawdź, czy plik istnieje."

#### Scenario: No dictionary files available
- **WHEN** no dictionary file is found in default location
- **THEN** display error: "Błąd: Nie znaleziono słownika. Umieść plik .json lub .csv w katalogu dictionaries/."

#### Scenario: Unsupported file format
- **WHEN** user specifies a file with unsupported extension
- **THEN** display error: "Błąd: Nieobsługiwany format pliku: [ext]. Obsługiwane formaty: .json, .csv"

#### Scenario: Invalid JSON structure
- **WHEN** dictionary file contains invalid JSON
- **THEN** display error with details about the JSON parse error

#### Scenario: Empty dictionary
- **WHEN** dictionary file is empty or contains no valid entries
- **THEN** display error: "Błąd: Słownik jest pusty lub nie zawiera prawidłowych wpisów."

#### Scenario: Missing search term
- **WHEN** user runs search without providing a word
- **THEN** display: "Błąd: Podaj słowo do wyszukania. Użycie: wfdt search [słowo]"

#### Scenario: Missing browse filters
- **WHEN** user runs browse without any filters
- **THEN** display: "Błąd: Podaj przynajmniej jeden filtr (-i dla tier, -c dla kategoria). Przykład: wfdt browse -i 5"
