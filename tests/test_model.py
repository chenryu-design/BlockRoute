from blockroute.model import BlockGraph


def test_simple_route_exists():
    graph = BlockGraph()
    graph.add_block("a")
    graph.add_block("b")
    graph.add_edge("a", "b")

    route = graph.find_route("a", "b")

    assert route is not None
    assert [b.name for b in route] == ["a", "b"]


def test_route_is_none_when_disconnected():
    graph = BlockGraph()
    graph.add_block("a")
    graph.add_block("b")

    assert graph.find_route("a", "b") is None

