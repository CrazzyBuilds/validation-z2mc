from z2mc.graphs.rooted_graph import RootedGraph, RootedGraphProtocol


class ParentTracer(RootedGraph):
    def __init__(self, operand, parents=None):
        if not isinstance(operand, RootedGraphProtocol):
            raise TypeError(f"Expected: RootedGraphProtocol. Got: {type(operand)}")
        self.operand = operand
        self.parents = {} if parents is None else parents

    def roots(self):
        neighbours = self.operand.roots()
        for vertex in neighbours:
            self.parents[vertex] = []
        return neighbours

    def neighbors(self, vertex):
        neighbours = self.operand.neighbors(vertex)
        for neighbor in neighbours:
            if self.parents.get(neighbor) is None:
                self.parents[neighbor] = [vertex]
        return neighbours

    def get_trace(self, target):
        if target is None or target not in self.parents:
            return []
        trace = [target]
        current = target
        while self.parents[current]:
            current = self.parents[current][0]
            trace.append(current)
        trace.reverse()
        return trace
