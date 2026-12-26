# API reference — audit-seediq-chess

This directory documents the public Python API surface of audit-seediq-chess.

- [index.md](index.md) — generated module, class, and function reference with signatures and docstrings.

`index.md` is generated from the source by `scripts/build_api_docs.py` (AST-based, no imports or network required). Do not hand-edit it; regenerate after changing public modules or docstrings:

```bash
python scripts/build_api_docs.py --root . --source checks --write
python scripts/build_api_docs.py --root . --source checks --check
```

The generator scans the `checks/` scripts (`--source checks`). The top-level CLI is `checks/run_checks.py`; optional source/model flags require external inputs documented in the repository README.
