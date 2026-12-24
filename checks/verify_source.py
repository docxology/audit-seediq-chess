"""Verify v1.0 locally without uploading a paper or printing its text."""

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

import argparse
import hashlib
import json
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parents[1]
m = json.loads((root / "sources/game-over-v1.0/manifest.json").read_text())
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("path", type=Path)
parser.add_argument(
    "--text", action="store_true", help="check saved layout extraction only"
)
args = parser.parse_args()
data = args.path.read_bytes()
if not args.text:
    if hashlib.md5(data).hexdigest() != m["pdf_md5"]:
        raise SystemExit(
            "PDF differs from v1.0 deposit checksum. Review as a separate version."
        )
    if (
        len(data) != m["pdf_bytes"]
        or hashlib.sha256(data).hexdigest() != m["pdf_sha256"]
    ):
        raise SystemExit("Binary fingerprint mismatch")
    print(
        "PDF matched the recorded MD5. Local SHA-256", hashlib.sha256(data).hexdigest()
    )
    data = subprocess.check_output(
        ["pdftotext", "-layout", str(args.path.resolve()), "-"]
    )
pages = data.decode("utf-8").split("\f")
if not pages[-1].strip():
    pages.pop()
got = {
    str(i): hashlib.sha256(" ".join(p.split()).encode()).hexdigest()
    for i, p in enumerate(pages, 1)
}
expected = m["page_sha256"]
changed = sorted(
    int(i) for i in set(got) | set(expected) if got.get(i) != expected.get(i)
)
if changed or len(pages) != m["pages"]:
    raise SystemExit(
        f"Check extraction settings or revision. Differing pages {changed}"
    )
print(
    len(pages),
    "page text hashes match. Exact extraction byte match:",
    hashlib.sha256(data).hexdigest() == m["extraction_sha256"],
)
