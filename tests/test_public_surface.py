"""Offline checks for the public document surface and repository standard."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def _run(script: str, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-B", str(ROOT / script), *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def test_required_standard_documents_exist() -> None:
    for rel in (
        "README.md",
        "LICENSE",
        "CITATION.cff",
        "CHANGELOG.md",
        "AGENTS.md",
        "CONTRIBUTING.md",
        "pyproject.toml",
        "docs/README.md",
        "docs/documentation-index.md",
        "docs/repository-standard.md",
        "docs/verification.md",
        "docs/api/README.md",
        "docs/api/index.md",
        "docs/manuscript/README.md",
        "docs/manuscript/config.yaml",
        "docs/manuscript/references.bib",
    ):
        path = ROOT / rel
        assert path.is_file() and path.stat().st_size > 0, rel


def test_manuscript_config_lists_existing_token_free_sections() -> None:
    config = yaml.safe_load((ROOT / "docs/manuscript/config.yaml").read_text(encoding="utf-8"))
    assert config["paper"]["version"] == "2026.12.29"
    assert config["authors"]
    assert isinstance(config["publication"], dict) and config["publication"]
    files = config["files"]
    assert files and all(isinstance(name, str) for name in files)
    base = ROOT / "docs" / "manuscript"
    for name in files:
        path = (base / name).resolve()
        assert path.is_relative_to(base.resolve()), name
        assert path.is_file() and path.stat().st_size > 0, name
        assert "{{" not in path.read_text(encoding="utf-8")
    assert (base / "references.bib").stat().st_size > 0


def test_version_consistency_scripts_pass() -> None:
    version = _run("scripts/check_versioning.py", "--root", ".")
    assert version.returncode == 0, version.stdout + version.stderr
    manuscript = _run("scripts/check_manuscript.py", "--root", ".")
    assert manuscript.returncode == 0, manuscript.stdout + manuscript.stderr
    api = _run("scripts/build_api_docs.py", "--root", ".", "--source", "checks", "--check")
    assert api.returncode == 0, api.stdout + api.stderr


def test_navigation_inventory_and_links() -> None:
    completed = _run("checks/navigation.py")
    assert completed.returncode == 0, completed.stdout + completed.stderr


def test_issue_notes_cover_75_standalone_topics() -> None:
    notes = sorted((ROOT / "issues").glob("[0-9][0-9][0-9].md"))
    assert [note.stem for note in notes] == [f"{i:03d}" for i in range(1, 76)]
    index = (ROOT / "issues" / "README.md").read_text(encoding="utf-8")
    for note in notes:
        assert f"[{note.stem} ·" in index
        text = note.read_text(encoding="utf-8")
        assert "zenodo.org/records/25309463" in text


def test_cases_and_reference_registers_are_complete() -> None:
    cases = (ROOT / "cases.md").read_text(encoding="utf-8")
    for i in range(1, 42):
        assert f"| {i:02d} |" in cases
    references = (ROOT / "review" / "references.md").read_text(encoding="utf-8")
    rows = [line for line in references.splitlines() if line.startswith("| ") and " · " in line]
    assert len(rows) == 69


def test_announcement_evidence_records_both_december_posts() -> None:
    payload = json.loads((ROOT / "announcement-evidence.json").read_text(encoding="utf-8"))
    labels = {capture["label"]: capture for capture in payload["captures"]}
    for label in ("september-chess", "endgames", "december-earlier", "december-later"):
        assert label in labels
    assert labels["december-earlier"]["linked_record"] == "https://zenodo.org/records/25309463"
    assert labels["december-later"]["linked_record"] == "https://zenodo.org/records/25309463"
    assert labels["december-earlier"]["datePublished"] < labels["december-later"]["datePublished"]


def test_precedence_audit_is_linked_from_docs() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "docs/README.md" in readme
    assert "docs/verification.md" in readme
    assert "CITATION.cff" in readme
    index = (ROOT / "docs" / "documentation-index.md").read_text(encoding="utf-8")
    assert "[precedence-audit.md]" not in index  # root-level doc, not under docs/
    assert "[manuscript/README.md]" in index
