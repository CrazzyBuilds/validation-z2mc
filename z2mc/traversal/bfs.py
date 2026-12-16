from collections import deque

from z2mc.graphs.rooted_graph import RootedGraph


def bfs_search(rooted_graph, predicate=None):
    if not isinstance(rooted_graph, RootedGraph):
        raise TypeError(f"Expected: RootedGraph. Got: {type(rooted_graph)}")
    if predicate is not None and not callable(predicate):
        raise TypeError(f"Expected: callable predicate. Got: {type(predicate)}")

    initial = True
    known = set()
    frontier = deque()
    while frontier or initial:
        neighbors = (
            rooted_graph.roots() if initial else rooted_graph.neighbors(frontier.popleft())
        )
        initial = False
        for vertex in neighbors:
            if vertex not in known:
                known.add(vertex)
                if predicate is not None and predicate(vertex):
                    return (vertex, known)
                frontier.append(vertex)
    return (None, known)


def breadth_first_traversal(rooted_graph):
    _, known = bfs_search(rooted_graph)
    return known
