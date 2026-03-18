# Contributing to Warframe Dictionary

Thank you for your interest in contributing!

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/your-username/wfdt.git`
3. Install dependencies: `uv pip install -e ".[dev]"`

## Development

```bash
# Run tests
pytest

# Run with coverage
pytest --cov=src

# Lint code
ruff check .
```

## Pull Request Process

1. Ensure all tests pass before submitting
2. Update documentation for any new features
3. Follow the existing code style
4. Keep commits atomic and well-described

## Code Style

- Follow PEP 8 guidelines
- Use type hints where appropriate
- Write docstrings for public functions

## Reporting Issues

Please report bugs via GitHub Issues with:
- Python version
- Steps to reproduce
- Expected vs actual behavior
