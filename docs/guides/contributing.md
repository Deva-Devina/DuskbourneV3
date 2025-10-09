# Contributing Guide

Thank you for your interest in contributing to Duskbourne Division!

## Ground Rules

- Follow Python 3.12 standards and the style guide in `docs/guides/python_style_guide.md`.
- Write clear, data-driven code; keep performance and readability in mind.
- Update or add tests for your changes.
- Update relevant docs in `docs/` when behavior or structure changes.

## Development Setup

1. Create a virtual environment and install deps:
```bash
python -m venv venv
venv\\Scripts\\activate  # Windows
# or: source venv/bin/activate
pip install -r requirements.txt
```
2. (Optional) Install dev tools:
```bash
pip install -e .[dev]
```

## Branching & Commits

- Use feature branches: `feature/<short-description>` or `fix/<short-description>`.
- Write descriptive commit messages.
- Keep PRs focused and appropriately sized.

## Testing

- Run tests locally:
```bash
pytest -v
```
- Aim to cover new or changed logic with tests.

## Linting & Formatting

- Format with Black and lint with Flake8.
- If using pre-commit, run:
```bash
pre-commit run --all-files
```

## Pull Requests

- Include a summary, motivation, and screenshots/logs if relevant.
- Link any related tasks from `tasks/tasks.json`.
- Ensure CI checks pass.

## Issue Reporting

- Describe the issue clearly with steps to reproduce.
- Include environment info (OS, Python version) and logs/traces.

## Code of Conduct

- Be respectful and collaborative.
- Welcome constructive feedback.

---

By contributing, you agree that your contributions will be licensed under the project’s MIT license.
