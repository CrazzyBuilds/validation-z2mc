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
        if isinstance(n, bool) or not isinstance(n, int) or n <= 0:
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
