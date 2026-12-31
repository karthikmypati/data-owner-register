"""Compare dataset ownership with a staff roster and surface unassigned datasets and stale owner IDs. Summarize workload for active owners."""
import argparse
import json
import sys
from pathlib import Path



def analyze(data):
    """Process a decoded JSON value and return a JSON-compatible result."""
    counts = dict.fromkeys(data["staff"], 0)
    missing, stale = [], []
    for asset, owner in sorted(data["assets"].items()):
        if not owner:
            missing.append(asset)
        elif owner not in counts:
            stale.append(asset)
        else:
            counts[owner] += 1
    return {"unassigned": missing, "stale": stale, "counts": counts}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default=Path(__file__).with_name("example.json"),
                        help="JSON input path, or - to read standard input")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8-sig")
        result = analyze(json.loads(raw))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, LookupError, ArithmeticError, AttributeError) as exc:
        parser.error(f"Check the input file and field types ({type(exc).__name__})")


if __name__ == "__main__":
    main()
