import sys

from z2mc.graphs import ParentTracer, RootedGraph
from z2mc.traversal import bfs_search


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


def solve_hanoi(n: int):
    hanoi = Hanoi(n)
    tracer = ParentTracer(hanoi)
    goal = HanoiConfig(((), (), tuple(range(n, 0, -1))))
    target, visited = bfs_search(tracer, lambda c: c == goal)
    return tracer.get_trace(target), visited


if __name__ == "__main__":
    disks = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    trace, visited = solve_hanoi(disks)
    print(f"Hanoi({disks}): {len(trace) - 1} coups ({len(visited)} états dans K)")
    for step, config in enumerate(trace):
        print(f"  {step}: {config}")
