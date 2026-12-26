# Contributing to audit-seediq-chess

1. Read [AGENTS.md](AGENTS.md), [audit-method.md](audit-method.md), and
   [docs/repository-standard.md](docs/repository-standard.md).
2. Create a focused branch from `main`; preserve the note-numbering scheme
   (`issues/001.md`–`issues/075.md`) and the standalone scope of each note.
3. If you add or change a check, make it deterministic, offline by default, and
   documented in [docs/verification.md](docs/verification.md). For corrections,
   identify the note number, edition, page, and evidence that changes the reading.
4. Keep manuscript sections, `CHANGELOG.md`, and metadata in sync; never commit
   confidential material or the third-party PDF.
5. Run the local checks:

   ```sh
   python3 -m pip install pytest pyyaml
   python3 -m pytest tests/ -q
   python3 checks/run_checks.py
   python3 scripts/check_versioning.py --root .
   python3 scripts/check_manuscript.py --root . --render
   python3 scripts/check_manuscript.py --root . --check-render
   python3 scripts/build_api_docs.py --root . --source checks --check
   ```

6. Open a pull request with problem, change, and validation evidence. Required
   CI checks must pass; do not bypass gates, force-push, or move tags.
