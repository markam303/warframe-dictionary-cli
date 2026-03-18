## 1. Implementation

- [x] 1.1 Modify `format_browse_results` in `src/warframe_dictionary/cli/main.py` to always group by subcategory
- [x] 1.2 Update browse command logic to support listing all categories
- [x] 1.3 Update README.md with category information and browse examples
- [x] 1.4 Test the changes with various browse commands

## 2. Validation

- [x] 2.1 Run `wfdt browse -i 5` and verify grouped output
- [x] 2.2 Run `wfdt browse -i 5 -c Mods` and verify consistent style
- [x] 2.3 Run `wfdt browse -i 5 -c Resources_And_Currencies` to verify category works
- [x] 2.4 Verify README.md contains category list
