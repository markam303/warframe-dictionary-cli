## 1. Implementation

- [x] 1.1 Define Entry dataclass with canonical schema
- [x] 1.2 Create CSV loader with strict validation
- [x] 1.3 Remove JSON loader completely
- [x] 1.4 Update loader.py to use Entry list
- [x] 1.5 Create separate lookup builder for search
- [x] 1.6 Update search.py to work with Entry list
- [x] 1.7 Update main.py to use new data structure

## 2. Validation

- [x] 2.1 Verify CSV loads correctly with all fields
- [x] 2.2 Verify validation catches invalid data
- [x] 2.3 Verify search still works
- [x] 2.4 Verify browse still works

## 3. Code Cleanup (Post-Implementation)

- [x] 3.1 Add constants: MAX_SUBCATEGORY_LEVELS and KNOWN_CATEGORIES
- [x] 3.2 Remove dead code: build_lookup_dict, build_partial_lookup from loader.py
- [x] 3.3 Remove unused functions from search.py: filter_items, group_by_category_subcategory, group_by_subcategory
- [x] 3.4 Add logging configuration to main.py
- [x] 3.5 Remove unused imports (Any) from main.py and search.py
