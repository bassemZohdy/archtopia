"""Validate and score a DAP project without changing its files. The report goes to standard output as JSON."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from dap.scoring import evaluate_project


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--config", type=Path, help="use this file instead of process/config.json")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace", newline="\n")  # the same bytes on Windows
    try:
        report = evaluate_project(args.project, args.config)
    except ImportError as exc:
        print(f"DAP validation failed: {exc}. tools/evaluate/README.md says how to install it.", file=sys.stderr)
        return 2
    except Exception as exc:  # an uncaught error would end with 1, which means "assessed but blocked"
        print(f"DAP validation failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["gate"]["ready"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
