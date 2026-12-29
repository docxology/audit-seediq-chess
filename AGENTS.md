# AGENTS.md — audit-seediq-chess

Working rules for human and AI contributors.

- Keep the notes' scope honest: respect the reserved core methods, make no
  overall assessment of the paper or authors, and keep every claim tied to the
  cited v1.0 edition and specified check.
- Follow [docs/repository-standard.md](docs/repository-standard.md); keep
  `docs/`, `docs/manuscript/`, `docs/api/`, tests, CI, and version metadata in sync.
- Keep versions consistent at `2026.12.29` across `pyproject.toml`, `CITATION.cff`,
  and `CHANGELOG.md`, verified by `scripts/check_versioning.py`.
- Require Python assertions enabled (`python3`, never `-O`) for checks; default
  checks must remain offline and must not require the third-party PDF.
- Never hand-edit generated artifacts, commit the third-party PDF, add secrets,
  force-push, move tags, or bypass failing gates.
- Run the commands in [docs/verification.md](docs/verification.md).
