import unittest

from z2mc.graphs import DictionaryRootedGraph, EdgeListRootedGraph, ParentTracer
from z2mc.traversal import bfs_search, breadth_first_search, breadth_first_traversal


class TestBFS(unittest.TestCase):
    def setUp(self):
        self.graph1 = DictionaryRootedGraph({1: [2, 3], 2: [3, 4]}, [1, 3])
        self.graph2 = DictionaryRootedGraph(
            {
                0: [5, 6, 8],
                1: [],
                2: [7, 8],
                3: [2, 3],
                4: [5, 11],
                5: [6],
                6: [1, 3, 6],
                7: [0, 1],
                8: [5, 7, 9],
                9: [4, 7],
                11: [2],
            },
            [0],
        )
        self.graph3 = EdgeListRootedGraph(
            [(1, 2), (1, 3), (2, 3), (2, 4)],
            [1, 3],
        )

    def test_bfs_argument_validation(self):
        with self.assertRaises(TypeError):
            breadth_first_traversal(None)
        with self.assertRaises(TypeError):
            breadth_first_traversal({1: [2]})
        with self.assertRaises(TypeError):
            breadth_first_search(self.graph1, "not callable")
        with self.assertRaises(TypeError):
            bfs_search(self.graph1, "not callable")

    def test_bfs_traversal_results(self):
        self.assertEqual(breadth_first_traversal(self.graph1), {1, 2, 3, 4})
        self.assertEqual(
            breadth_first_traversal(self.graph2),
            {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11},
        )
        self.assertEqual(breadth_first_traversal(self.graph3), {1, 2, 3, 4})
        self.assertEqual(
            breadth_first_traversal(self.graph1),
            breadth_first_traversal(self.graph3),
        )

    def test_breadth_first_search_with_opaque_accumulator(self):
        def collect_evens(vertex, evens):
            if vertex % 2 == 0:
                evens.append(vertex)
            return False

        evens, visited = breadth_first_search(self.graph1, collect_evens, [])
        self.assertEqual(set(evens), {2, 4})
        self.assertEqual(visited, {1, 2, 3, 4})

    def test_breadth_first_search_early_termination_excludes_match_from_known(self):
        def stop_on_two(vertex, state):
            if vertex == 2:
                state.append(vertex)
                return True
            return False

        found, visited = breadth_first_search(self.graph1, stop_on_two, [])
        self.assertEqual(found, [2])
        self.assertNotIn(2, visited)
        self.assertIn(1, visited)

    def test_bfs_search_matches_root_immediately(self):
        target, visited = bfs_search(self.graph1, lambda v: v == 1)
        self.assertEqual(target, 1)
        self.assertEqual(visited, set())

    def test_duck_typed_graph_supported_by_bfs_and_tracer(self):
        class DuckGraph:
            def roots(self):
                return [0]

            def neighbors(self, vertex):
                return [vertex + 1] if vertex < 3 else []

        graph = DuckGraph()
        self.assertEqual(breadth_first_traversal(graph), {0, 1, 2, 3})

        tracer = ParentTracer(graph)
        target, _ = bfs_search(tracer, lambda v: v == 3)
        self.assertEqual(target, 3)
        self.assertEqual(tracer.get_trace(3), [0, 1, 2, 3])


if __name__ == "__main__":
    unittest.main()
