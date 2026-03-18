## fix-circular-import

- [x] 1.1 Create `core/constants.py` with DEFAULT_DICT_PATH, DEFAULT_DICT_CSV
- [x] 1.2 Update `cli/main.py` to import from constants
- [x] 1.3 Update `core/services.py` to import from constants
- [x] 1.4 Update `loader/loader.py` to import from constants (removes circular import)
- [x] 1.5 Verify no circular imports remain
- [x] 1.6 Run tests to verify functionality
