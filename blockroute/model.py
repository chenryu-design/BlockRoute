from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Optional, Set


class BlockRouteError(Exception):
    """Base error for BlockRoute-specific failures."""


@dataclass
class Block:
    """A minimal representation of a workflow step."""

    name: str
    metadata: Dict[str, str] = field(default_factory=dict)


class BlockGraph:
    """
    A directed graph of blocks.

    The graph is intentionally small in scope:

    - Nodes are identified by string names.
    - Edges are stored as adjacency lists.
    - No attempt is made to be especially efficient.
    """

    def __init__(self) -> None:
        self._blocks: Dict[str, Block] = {}
        self._edges: Dict[str, Set[str]] = {}

    def add_block(self, name: str, **metadata: str) -> None:
        if name in self._blocks:
            raise BlockRouteError(f"Block '{name}' already exists")
        self._blocks[name] = Block(name=name, metadata=dict(metadata))
        self._edges.setdefault(name, set())

    def add_edge(self, source: str, target: str) -> None:
        if source not in self._blocks or target not in self._blocks:
            raise BlockRouteError("Both source and target must exist before linking")
        self._edges.setdefault(source, set()).add(target)

    def blocks(self) -> Iterable[Block]:
        return self._blocks.values()

    def neighbors(self, name: str) -> Iterable[Block]:
        if name not in self._blocks:
            raise BlockRouteError(f"Unknown block '{name}'")
        for neighbor_name in self._edges.get(name, set()):
            yield self._blocks[neighbor_name]

    def as_dict(self) -> Dict[str, Dict[str, Dict[str, str]]]:
        """
        Return a plain serialisable representation of the graph.

        This is handy for debugging or quick-and-dirty exports.
        """
        blocks = {
            name: {"metadata": dict(block.metadata)}
            for name, block in self._blocks.items()
        }
        edges = {
            source: sorted(targets)
            for source, targets in self._edges.items()
        }
        return {"blocks": blocks, "edges": edges}

    def find_route(self, start: str, end: str) -> Optional[List[Block]]:
        """
        Find a simple route from start to end using breadth-first search.

        Returns a list of blocks if a route is found, otherwise None.
        """
        if start not in self._blocks:
            raise BlockRouteError(f"Unknown block '{start}'")
        if end not in self._blocks:
            raise BlockRouteError(f"Unknown block '{end}'")

        queue: List[List[str]] = [[start]]
        visited: Set[str] = {start}

        while queue:
            path = queue.pop(0)
            current = path[-1]
            if current == end:
                return [self._blocks[name] for name in path]
            for neighbor in self._edges.get(current, set()):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(path + [neighbor])
        return None
