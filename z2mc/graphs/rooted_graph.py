from abc import ABC, abstractmethod
from typing import Protocol, runtime_checkable


@runtime_checkable
class RootedGraphProtocol(Protocol):
    def roots(self): ...

    def neighbors(self, vertex): ...


class RootedGraph(ABC):
    @abstractmethod
    def roots(self):
        pass

    @abstractmethod
    def neighbors(self, vertex):
        pass

    @staticmethod
    def _validate_roots_type(roots):
        if not isinstance(roots, list):
            raise TypeError(f"Expected: list for roots. Got: {type(roots)}")

    @staticmethod
    def _validate_roots_non_empty(roots):
        if len(roots) == 0:
            raise ValueError("Expected: non-empty list for roots. Got empty list")


class DictionaryRootedGraph(RootedGraph):
    def __init__(self, graph, roots):
        if not isinstance(graph, dict):
            raise TypeError(f"Expected: dict for graph. Got: {type(graph)}")
        self._validate_roots_type(roots)
        for vertex, neighbors in graph.items():
            if not isinstance(neighbors, list):
                raise TypeError(
                    f"Expected: list of neighbors for vertex {vertex}. Got: {type(neighbors)}"
                )
        if len(graph) == 0:
            raise ValueError("Expected: non-empty dict for graph. Got empty dict")
        self._validate_roots_non_empty(roots)

        self._graph = graph
        self._roots = roots

    def roots(self):
        return self._roots

    def neighbors(self, vertex):
        return self._graph.get(vertex, [])


class EdgeListRootedGraph(RootedGraph):
    def __init__(self, edges, roots):
        if not isinstance(edges, list):
            raise TypeError(f"Expected: list for edges. Got: {type(edges)}")
        self._validate_roots_type(roots)
        for edge in edges:
            if not isinstance(edge, tuple):
                raise TypeError(f"Expected: tuple for edge. Got: {type(edge)}")
            if len(edge) != 2:
                raise ValueError(f"Expected: 2-tuple for edge. Got length {len(edge)}")
        if len(edges) == 0:
            raise ValueError("Expected: non-empty list for edges. Got empty list")
        self._validate_roots_non_empty(roots)

        self._edges = edges
        self._roots = roots

    def roots(self):
        return self._roots

    def neighbors(self, vertex):
        return [v for u, v in self._edges if u == vertex]

    @classmethod
    def from_file(cls, filepath):
        with open(filepath, "r", encoding="utf-8") as file:
            lines = []
            for raw_line in file:
                clean = raw_line.split("#", 1)[0].strip()
                if clean:
                    lines.append(clean)

        if len(lines) < 2:
            raise ValueError("File must contain a roots line and at least one edge")

        roots = [int(x) for x in lines[0].split()]
        edges = []
        for line in lines[1:]:
            parts = line.split()
            if len(parts) != 2:
                raise ValueError(f"Expected 2 vertices per edge line. Got: {line!r}")
            edges.append((int(parts[0]), int(parts[1])))

        return cls(edges, roots)
