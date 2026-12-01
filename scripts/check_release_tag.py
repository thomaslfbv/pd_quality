"""Check a proposed release tag against the checkout (requires Python 3.11+)."""

import argparse
from pathlib import Path
import tomllib

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("tag", help="proposed tag, including the v prefix")
args = parser.parse_args()

with (Path(__file__).resolve().parents[1] / "pyproject.toml").open("rb") as project:
    expected = "v" + tomllib.load(project)["project"]["version"]
if args.tag != expected:
    parser.exit(1, f"Expected tag {expected}, got {args.tag}\n")
print(f"Tag {expected} matches the project version.")
