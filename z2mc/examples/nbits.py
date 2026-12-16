import sys

from z2mc.graphs import RootedGraph
from z2mc.traversal import bfs_search


class NBits(RootedGraph):
    def __init__(self, n: int, ini: list):
        if isinstance(n, bool) or not isinstance(n, int) or n <= 0:
            raise ValueError(f"Expected: positive int for n. Got: {n!r}")
        self._validate_roots_type(ini)
        self._validate_roots_non_empty(ini)

        self.n = n
        self.ini = ini

    def roots(self):
        return self.ini

    def neighbors(self, configuration: int):
        return [configuration ^ (1 << i) for i in range(self.n)]


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    goal = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    target, visited = bfs_search(NBits(n, [0]), lambda x: x == goal)
    print(f"NBits({n}) -> cible {target} ({len(visited)} états dans K)")
