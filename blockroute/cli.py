from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable

from .loader import load_workflow
from .model import Block, BlockRouteError


def _format_route(blocks: Iterable[Block]) -> str:
    names = [b.name for b in blocks]
    return " -> ".join(names)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="blockroute", description="Inspect simple workflow graphs from YAML files."
    )
    parser.add_argument(
        "workflow",
        type=Path,
        help="Path to a YAML workflow file.",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("list", help="List blocks in the workflow.")

    route_parser = subparsers.add_parser("route", help="Find a route between two blocks.")
    route_parser.add_argument("start", help="Name of the starting block.")
    route_parser.add_argument("end", help="Name of the target block.")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        graph = load_workflow(args.workflow)
    except BlockRouteError as exc:
        parser.error(str(exc))
        return 2

    if args.command == "list":
        for block in graph.blocks():
            print(block.name)
        return 0

    if args.command == "route":
        route = graph.find_route(args.start, args.end)
        if route is None:
            print("No route found.")
        else:
            print(_format_route(route))
        return 0

    parser.error("Unknown command")
    return 2


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())

