"""Local integrity test. Poppler required. Does not verify source truth or network availability."""

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

import sys
import hashlib
import json
import re
import subprocess
from pathlib import Path

r = Path(__file__).resolve().parents[1]
d = r / "review"
doc = json.loads((d / "callouts.json").read_text())
pdf = (
    Path(sys.argv[1])
    if len(sys.argv) == 2
    else r / "sources/game-over-v1.0/Seed_IQ_GameOver_v1.pdf"
)
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == doc["source_sha256"]
pages = (
    subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"])
    .decode()
    .split("\f")[:-1]
)
assert len(pages) == 65
bib = [
    (int(n), i)
    for i, p in enumerate(pages, 1)
    if i >= 63
    for n in re.findall(r"^\[(\d+)\]", p, re.M)
]
assert [n for n, _ in bib] == list(range(1, 70))
assert bib == [(x["number"], x["bibliography_page"]) for x in doc["entries"]]
observed = []
for i, p in enumerate(pages[:62], 1):
    for m in re.finditer(r"\[([0-9–, -]+)\]", p):
        group = []
        for segment in m[1].split(","):
            bounds = list(map(int, re.split("[–-]", segment)))
            group.extend(range(bounds[0], bounds[-1] + 1))
        observed.append([i, m[0], group])
# The six unmatched author-year pointers have no bracket IDs on page 8.
for n, key in [
    (61, "Fraenkel"),
    (63, "Daskalakis"),
    (64, "Fabrikant"),
    (65, "Tsitsiklis"),
    (66, "Bernstein"),
    (67, "Natarajan"),
]:
    assert key in pages[7] and key in " ".join(pages[62:])
    observed.append([8, "author-year", [n]])
assert observed == doc["occurrences"]
for ref in doc["entries"]:
    assert ref["pages"] == sorted(i for i, _, ns in observed if ref["number"] in ns)
assert doc["unlinked"] == [x["number"] for x in doc["entries"] if not x["pages"]]
assert sum(len(ids) for _, _, ids in observed) == 86
review = (d / "pages.md").read_text()
assert list(map(int, re.findall(r"^## Page (\d+)$", review, re.M))) == list(
    range(1, 66)
)
assert (
    len(re.findall(r"^\| (?:\[)?\d+ · ", (d / "references.md").read_text(), re.M)) == 69
)
for n in range(1, 76):
    assert f"issues/{n:03}.md" in review
    assert f"# Issue {n:03} · " in (r / f"issues/{n:03}.md").read_text()
print(
    "65 pages, 69 entries, 86 mentions, 16 unlinked records and 75 issue cross-references checked"
)
