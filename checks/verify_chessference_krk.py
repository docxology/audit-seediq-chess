"""Probe the public paper-v1 KRK sidecar without importing either project's code."""

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

import collections
import hashlib
import json
import struct
from pathlib import Path
from sys import argv

if len(argv) != 2:
    raise SystemExit("Usage: python3 verify_chessference_krk.py PATH_TO_KRK_SIDECAR")
content = Path(argv[1]).read_bytes()
assert (
    hashlib.sha256(content).hexdigest()
    == "dfbd34d897bb548c4e421ec70f0a508017464a260ff49889cf3b7facd1f9511a"
)
magic, hdr, body = content.split(b"\n", 2)
assert magic == b"GNN-CHESS-SIDECAR/1"
arrays = {}
for field in json.loads(hdr)["arrays"]:
    fmt = {"<u4": "<I", "|i1": "<b", "<i2": "<h", "|u1": "<B"}[field["dtype"]]
    start = field["offset"]
    arrays[field["name"]] = [
        entry[0]
        for entry in struct.iter_unpack(fmt, body[start : start + field["nbytes"]])
    ]
rows = dict(
    zip(
        arrays["index"],
        zip(arrays["wdl"], arrays["dtm"], arrays["moves"], strict=True),
        strict=True,
    )
)


def square(s):
    return ord(s[0]) - ord("a") + (int(s[1]) - 1) * 8


def transform(n, mirror_x, mirror_y, transpose):
    x, y = divmod(n, 8)[::-1]
    if transpose:
        x, y = y, x
    return (7 - y if mirror_y else y) * 8 + (7 - x if mirror_x else x)


def query(turn, *squares):
    options = []
    for mask in range(8):
        key = turn
        for value in squares:
            key = key * 64 + transform(value, mask & 1, mask & 2, mask & 4)
        options.append(key)
    return rows[min(options)]


root = list(map(square, ("c6", "e8", "h1")))
assert query(0, *root) == (1, 13, 21)
# After any legal White move in this specific position no occupancy or
# ray blockers occur along the rook's first-move paths.
w, b, r = root
destinations = []
for t in range(64):
    if t in root:
        continue
    if (
        max(abs(t % 8 - w % 8), abs(t // 8 - w // 8)) == 1
        and max(abs(t % 8 - b % 8), abs(t // 8 - b // 8)) > 1
    ):
        destinations.append((w, t))
    if t % 8 == r % 8 or t // 8 == r // 8:
        destinations.append((r, t))
out = collections.Counter()
for origin, target in destinations:
    result, dtm, _ = query(
        1, target if origin == w else w, b, target if origin == r else r
    )
    assert result == 1
    out[1 + dtm] += 1
    if dtm == 12:
        assert (origin, target) == (square("h1"), square("h7"))
assert out == {13: 1, 17: 4, 19: 8, 21: 6, 23: 2}, out
position = root[:]
full_line = [
    "h7",
    "d8",
    "d6",
    "e8",
    "d7",
    "f8",
    "e6",
    "e8",
    "d5",
    "f8",
    "g5",
    "e8",
    "g8",
]
for i, move in enumerate(full_line):
    slot = 1 if i % 2 == 1 else 0 if i in (2, 6) else 2
    position[slot] = square(move)
    result, dtm, moves = query((i + 1) % 2, *position)
    assert result == 1 and dtm == 12 - i and (moves > 0 or dtm == 0)
print(
    "verified pinned sidecar: root 13 plies, children",
    sorted(out.items()),
    "all 14 states match App. D",
)

for reply, count in [("d8", 20), ("f8", 22)]:
    assert query(0, square("c6"), square(reply), square("h7")) == (1, 11, count)
print("Both Kd8 and Kf8 retain 11 plies after Rh7.")

# Issue 056. The sidecar returns remaining plies after the selected move.
for king, rook, remaining in [
    ("c6", "h7", 12),
    ("d6", "h1", 16),
    ("c6", "d1", 16),
    ("c6", "f1", 16),
    ("c6", "h6", 16),
]:
    assert query(1, square(king), square("e8"), square(rook))[:2] == (1, remaining)
