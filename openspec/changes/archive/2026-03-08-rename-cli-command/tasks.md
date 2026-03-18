## 1. Implementation
- [x] 1.1 Update CLI entry point in pyproject.toml from `wf-dict` to `wfdt`
- [x] 1.2 Update README.md to use `wfdt` instead of `wf-dict`

## 2. Verification
- [x] 2.1 Reinstall package: `uv pip install -e .`
- [x] 2.2 Test new command: `wfdt Vitality`
- [x] 2.3 Verify tests still pass: `pytest`
