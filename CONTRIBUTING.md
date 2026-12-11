# Contributing to ZERO AGENTIC

Thank you for your interest in the project.

## Before opening a pull request
- Open an issue for substantial design or runtime changes.
- Keep changes focused and explain the motivation.
- Do not add provider credentials, API keys, personal data or private project contents.
- Do not enable shell, write, delete or network capabilities without a threat model and explicit review.

## Development setup
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Quality checks
```bash
ruff check .
pytest
```
Add tests for new behavior and security boundaries. Documentation-only changes should update affected guides and examples.

## Pull request checklist
- [ ] Scope and motivation are clear.
- [ ] Tests added or updated.
- [ ] `ruff check .` passes.
- [ ] `pytest` passes.
- [ ] Documentation updated.
- [ ] Security and privacy implications considered.
- [ ] No secrets, credentials or generated artifacts committed.

## Design standards
- Prefer small, explicit interfaces.
- Keep policy enforcement outside model prompts.
- Fail closed when authorization or context is missing.
- Preserve inspectable audit information without logging secrets.
- Mark planned functionality as planned.
