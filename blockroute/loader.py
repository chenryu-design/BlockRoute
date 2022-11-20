from pathlib import Path
from typing import Any, Mapping

import yaml

from .model import BlockGraph, BlockRouteError


def _ensure_mapping(data: Any, context: str) -> Mapping[str, Any]:
    if not isinstance(data, Mapping):
        raise BlockRouteError(f"Expected mapping for {context}")
    return data


def load_workflow(path: str | Path) -> BlockGraph:
    """
    Load a workflow description from a YAML file into a BlockGraph.

    The YAML format is intentionally small:

    ```yaml
    blocks:
      fetch_data:
        description: Download input data
      transform:
        description: Clean up the raw payload
    edges:
      - [fetch_data, transform]
    ```
    """
    p = Path(path)
    if not p.exists():
        raise BlockRouteError(f"Workflow file not found: {p}")

    content = p.read_text(encoding="utf-8")
    raw = yaml.safe_load(content) or {}
    root = _ensure_mapping(raw, "root")

    blocks = _ensure_mapping(root.get("blocks", {}), "blocks")
    edges = root.get("edges", []) or []

    graph = BlockGraph()

    for name, meta in blocks.items():
        meta_mapping = _ensure_mapping(meta or {}, f"block '{name}'")
        metadata = {str(k): str(v) for k, v in meta_mapping.items()}
        graph.add_block(name, **metadata)

    for pair in edges:
        if not isinstance(pair, (list, tuple)) or len(pair) != 2:
            raise BlockRouteError(f"Invalid edge entry: {pair!r}")
        src, dst = pair
        graph.add_edge(str(src), str(dst))

    return graph

