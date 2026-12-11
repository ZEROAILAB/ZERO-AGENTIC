"""ZERO Agentic command-line prototype."""
from __future__ import annotations

import argparse
import json

from zero_agentic.inspect import inventory
from zero_agentic.policy import CapabilityPolicy, resolve_project_root


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="zero-agentic", description="ZERO AI Lab model-directed agent harness prototype"
    )
    sub = parser.add_subparsers(dest="command", required=True)
    inspect_parser = sub.add_parser("inspect", help="List project files without executing them")
    inspect_parser.add_argument("path", nargs="?", default=".")
    inspect_parser.add_argument("--max-files", type=int, default=200)
    inspect_parser.add_argument("--max-depth", type=int, default=4)
    sub.add_parser("policy", help="Display default capability policy")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "policy":
        print(json.dumps(CapabilityPolicy().describe(), indent=2))
        return 0
    if args.command == "inspect":
        root = resolve_project_root(args.path)
        paths = inventory(root, max_files=args.max_files, max_depth=args.max_depth)
        payload = {"project_root": str(root), "files": paths, "count": len(paths)}
        print(json.dumps(payload, indent=2))
        return 0
    return 2
