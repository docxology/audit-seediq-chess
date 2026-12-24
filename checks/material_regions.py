"""Run against the models directory from the Active_Chessference paper-v1 archive."""

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

from collections import Counter
from pathlib import Path
import json
import struct
import sys
import hashlib

if len(sys.argv) != 2:
    raise SystemExit(
        "Usage: python3 material_regions.py PATH_TO_CHESSFERENCE_MODELS_DIR"
    )

digests = {
    "endgame_kpk_m2": "02b4ce8252876490a82cd6b19ab3766173eecd0f559b7ad7756f0decb5e4482d",
    "endgame_kqk_m4": "2da3549cd025c9344d1eb078d289e9417a82fb3064585fa97d4b6f8f49b86cdf",
    "endgame_krk_m3": "dfbd34d897bb548c4e421ec70f0a508017464a260ff49889cf3b7facd1f9511a",
}


def orbit_size(index):
    squares = [index // 64**i % 64 for i in range(3)]

    def transform(s, a, b, t):
        y, x = divmod(s, 8)
        if t:
            x, y = y, x
        return (7 - x if a else x, 7 - y if b else y)

    return len(
        {tuple(transform(s, i & 1, i & 2, i & 4) for s in squares) for i in range(8)}
    )


for name, digest in digests.items():
    data = (Path(sys.argv[1]) / (name + ".sidecar")).read_bytes()
    assert hashlib.sha256(data).hexdigest() == digest
    magic, header, body = data.split(b"\n", 2)
    assert magic == b"GNN-CHESS-SIDECAR/1"
    header = json.loads(header)
    arrays = {}
    for f in header["arrays"]:
        fmt = {"<u4": "<I", "|i1": "b", "<i2": "<h", "|u1": "B"}[f["dtype"]]
        arrays[f["name"]] = [
            v
            for (v,) in struct.iter_unpack(
                fmt, body[f["offset"] : f["offset"] + f["nbytes"]]
            )
        ]
    material = header["meta"]["material"]
    counts = Counter()
    for idx, w in zip(arrays["index"], arrays["wdl"], strict=True):
        counts[idx // 64**3, w] += 2 if material == "KPK" else orbit_size(idx)
    print(material, counts, sum(counts.values()), max(arrays["dtm"]))
    if material == "KPK":
        assert counts == {(0, 1): 124960, (0, 0): 38368, (1, 1): 97604, (1, 0): 70420}
    else:
        assert (sum(counts.values()), max(arrays["dtm"])) == {
            "KRK": (399112, 32),
            "KQK": (368452, 20),
        }[material]
