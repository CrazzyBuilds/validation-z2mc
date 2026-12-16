from z2mc.graphs.rooted_graph import RootedGraph


class NBits(RootedGraph):
    def __init__(self, n: int, ini: list):
        if not isinstance(n, int) or n <= 0:
            raise ValueError(f"Expected: positive int for n. Got: {n!r}")
        self._validate_roots_type(ini)
        self._validate_roots_non_empty(ini)

        self.n = n
        self.ini = ini

    def roots(self):
        return self.ini

    def neighbors(self, configuration: int):
        targets = []
        for i in range(self.n):
            if ((configuration >> i) & 1) > 0:
                target = configuration & ~(1 << i)
            else:
                target = configuration | (1 << i)
            targets.append(target)
        return targets
