"""Run the local examples and any requested source checks."""

import argparse
import subprocess
import sys
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "--pdf", type=Path, help="path to the Zenodo v1.0 file (requires pdftotext)"
)
parser.add_argument(
    "--models", type=Path, help="paper-v1 directory containing the three sidecars"
)
parser.add_argument(
    "--all-sizes", action="store_true", help="include the larger reduced chess census"
)
args = parser.parse_args()
if not __debug__:
    parser.error("Run with assertions enabled.")


def run(name, *params):
    print("Checking", name, flush=True)
    subprocess.run(
        [sys.executable, "-B", Path(__file__).with_name(name + ".py"), *params],
        check=True,
    )


run("navigation")
for name in (
    "paper_tables",
    "strategic_controls",
    "nonlocal_witnesses",
    "control_extensions",
    "kbnk_census",
    "tiger_and_braess",
    "atomic_routing",
):
    run(name)
run("reproduce_reduced_chess", "--transitions")
if args.all_sizes:
    run("reproduce_reduced_chess", "--all-sizes")
if args.pdf:
    run("verify_source", args.pdf.resolve())
    run("trace_review", args.pdf.resolve())
if args.models:
    run("material_regions", args.models)
    run("verify_chessference_krk", args.models / "endgame_krk_m3.sidecar")
print("Requested checks completed.")
