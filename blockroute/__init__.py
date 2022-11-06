"""
BlockRoute package.

This module exposes the small public surface of the project so it can
be used both from the CLI and from simple scripts while keeping the
internal model code decoupled.
"""

from .model import BlockGraph, BlockRouteError  # noqa: F401
from .loader import load_workflow  # noqa: F401

