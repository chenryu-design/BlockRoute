from pathlib import Path

from blockroute.loader import load_workflow


def test_loader_builds_graph(tmp_path: Path):
    workflow = tmp_path / "workflow.yaml"
    workflow.write_text(
        """
blocks:
  one:
    description: first
  two:
    description: second
edges:
  - [one, two]
""",
        encoding="utf-8",
    )

    graph = load_workflow(workflow)
    route = graph.find_route("one", "two")

    assert route is not None
    assert [b.name for b in route] == ["one", "two"]

