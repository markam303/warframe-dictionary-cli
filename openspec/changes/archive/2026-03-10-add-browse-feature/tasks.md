## 1. Implementation
- [x] 1.1 Add browse subcommand to CLI (argparse subparsers)
- [x] 1.2 Implement filter function in search module
- [x] 1.3 Implement grouped output by subcategory
- [x] 1.4 Add browse options: --importance, --category, --subcategory

## 2. Verification
- [x] 2.1 Test: `wfdt browse -i 5` shows all importance 5 items
- [x] 2.2 Test: `wfdt browse -i 5 -c Mods` shows mods grouped by subcategory
- [x] 2.3 Test: `wfdt browse -i 5 -c Primary` shows primary weapons (no results - no Primary category)
- [x] 2.4 Verify tests still pass
