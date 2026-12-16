from collections import deque

from z2mc.graphs.rooted_graph import RootedGraphProtocol


def breadth_first_search(rooted_graph, on_entry, opaque=None):
    if not isinstance(rooted_graph, RootedGraphProtocol):
        raise TypeError(f"Expected: RootedGraphProtocol. Got: {type(rooted_graph)}")
    if not callable(on_entry):
        raise TypeError(f"Expected: callable on_entry. Got: {type(on_entry)}")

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
                terminate = on_entry(vertex, opaque)
                if terminate:
                    return (opaque, known)
                known.add(vertex)
                frontier.append(vertex)
    return (opaque, known)


def breadth_first_traversal(rooted_graph):
    _, known = breadth_first_search(rooted_graph, lambda vertex, opaque: False)
    return known


def bfs_search(rooted_graph, predicate):
    if not callable(predicate):
        raise TypeError(f"Expected: callable predicate. Got: {type(predicate)}")

    def on_entry(vertex, state):
        if predicate(vertex):
            state["target"] = vertex
            return True
        return False

    state, known = breadth_first_search(rooted_graph, on_entry, {"target": None})
    return (state["target"], known)
