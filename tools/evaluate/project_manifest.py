"""List the assessed files of a DAP project with their hashes, or compare them with an earlier report."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from dap.snapshot import Snapshot, record_hashes, report_is_stale


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--compare", type=Path, help="an earlier report or manifest; adds the field stale")
    choice.add_argument("--record-hashes", action="store_true", help="print the hashes for process/state.json instead")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")  # the same bytes on Windows
    try:
        snapshot = Snapshot(args.project)
        current = record_hashes(snapshot) if args.record_hashes else snapshot.manifest
        if args.compare:
            old = json.loads(args.compare.read_text(encoding="utf-8"))
            if not isinstance(old, dict):
                raise ValueError("comparison must contain a manifest or report object")
            if "input_manifest" in old:
                current["stale"] = report_is_stale(args.project, old)
            else:
                previous = Snapshot(args.project, old.get("external_config")).manifest
                current["stale"] = old.get("sha256") != previous["sha256"]
    except (OSError, ValueError, TypeError, AttributeError, RecursionError) as exc:
        print(f"manifest refused: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(current, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
