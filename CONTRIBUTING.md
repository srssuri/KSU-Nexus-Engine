# Contributing

Thanks for helping build KSU Nexus Engine.

## Before opening a pull request

1. Read `docs/ARCHITECTURE.md` and `docs/SECURITY.md`.
2. Keep discovery read-only unless a change explicitly implements a reviewed operation.
3. Add tests for parsers, validators, capability detection, and safety checks.
4. Never include real device identifiers, personal data, tokens, or private logs.
5. Document supported model/build/kernel combinations; do not generalize from one device.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## Pull request expectations

Describe the problem, affected interfaces, tested devices/builds, failure modes, rollback behavior, and whether root is required. Changes that write to kernel interfaces require a threat/safety review and must default to disabled.
