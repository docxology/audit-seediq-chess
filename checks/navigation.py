"""Check the numbered inventory and local Markdown links without network access."""

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
confidence_levels = {
    "Identity only",
    "Abstract or excerpt",
    "Source text",
    "Independent derivation",
    "Access limits",
}
callouts = json.loads((root / "review/callouts.json").read_text())
for entry in callouts["entries"]:
    assert entry["evidence_consulted"]
    assert entry["confidence"] in confidence_levels
assert "| Confidence |" in (root / "review/references.md").read_text()
index = (root / "issues/README.md").read_text()
pages = (root / "review/pages.md").read_text()
notes = sorted((root / "issues").glob("[0-9]*.md"))
assert [p.stem for p in notes] == [f"{i:03}" for i in range(1, 76)]
for note in notes:
    heading, nav, observation, followup, links = note.read_text().strip().split("\n\n")
    assert heading.startswith(f"# Issue {note.stem} · ")
    assert f"[{heading.removeprefix('# Issue ')}]({note.name})" in index
    assert f"../issues/{note.name}" in pages
    assert "#page-" in nav and observation
    assert followup.startswith(("**Scope.**", "**Check.**", "**Question.**"))
    assert "zenodo.org/records/25309463" in links
assert re.findall(r"^\| (\d\d) \|", (root / "cases.md").read_text(), re.M) == [
    f"{i:02}" for i in range(1, 42)
]
count = 0
for path in root.rglob("*.md"):
    for href in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        if href.startswith(("http://", "https://")):
            continue
        rel, _, fragment = href.partition("#")
        target = (path.parent / rel).resolve() if rel else path
        assert target.is_relative_to(root) and target.exists(), (path, href)
        if target.is_dir():
            assert (target / "README.md").is_file()
        if fragment:
            assert fragment.startswith("page-")
            assert "## Page " + fragment[5:] in target.read_text().splitlines()
        count += 1
print(f"Checked 75 notes, 41 case rows and {count} local links.")
