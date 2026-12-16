from z2mc.graphs.rooted_graph import RootedGraph


class HanoiConfig:
    def __init__(self, pegs):
        self.pegs = pegs

    def __eq__(self, other):
        if not isinstance(other, HanoiConfig):
            return NotImplemented
        return self.pegs == other.pegs

    def __hash__(self):
        return hash(self.pegs)

    def __repr__(self):
        return f"HanoiConfig({self.pegs})"


class Hanoi(RootedGraph):
    def __init__(self, n: int):
        if not isinstance(n, int) or n <= 0:
            raise ValueError(f"Expected: positive int for n. Got: {n!r}")
        self.n = n

    def roots(self):
        return [HanoiConfig((tuple(range(self.n, 0, -1)), (), ()))]

    def neighbors(self, configuration: HanoiConfig):
        targets = []
        for i in range(3):
            if configuration.pegs[i]:
                disk = configuration.pegs[i][-1]
                for j in range(3):
                    if i != j:
                        dst_peg = configuration.pegs[j]
                        if not dst_peg or dst_peg[-1] > disk:
                            new_pegs = list(configuration.pegs)
                            new_pegs[i] = new_pegs[i][:-1]
                            new_pegs[j] = dst_peg + (disk,)
                            targets.append(HanoiConfig(tuple(new_pegs)))
        return targets


class ParentTracer(RootedGraph):
    def __init__(self, operand, parents=None):
        self.operand = operand
        self.parents = {} if parents is None else parents

    def roots(self):
        neighbours = self.operand.roots()
        for n in neighbours:
            self.parents[n] = []
        return neighbours

    def neighbors(self, vertex):
        neighbours = self.operand.neighbors(vertex)
        for n in neighbours:
            if self.parents.get(n) is None:
                self.parents[n] = [vertex]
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
