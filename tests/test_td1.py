import tempfile
import unittest
from pathlib import Path

from z2mc.examples.hanoi import Hanoi, HanoiConfig, ParentTracer
from z2mc.examples.nbits import NBits
from z2mc.examples.person import Person
from z2mc.graphs.rooted_graph import (
    DictionaryRootedGraph,
    EdgeListRootedGraph,
    RootedGraph,
)
from z2mc.traversal.bfs import bfs_search, breadth_first_traversal


class TestTD1(unittest.TestCase):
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

    def test_abstract_rooted_graph(self):
        with self.assertRaises(TypeError):
            RootedGraph()

    def test_dictionary_rooted_graph_validation(self):
        with self.assertRaises(TypeError):
            DictionaryRootedGraph()
        with self.assertRaises(TypeError):
            DictionaryRootedGraph({}, None)
        with self.assertRaises(TypeError):
            DictionaryRootedGraph(None, [1])
        with self.assertRaises(TypeError):
            DictionaryRootedGraph({1: None}, [1])
        with self.assertRaises(ValueError):
            DictionaryRootedGraph({1: [2]}, [])
        with self.assertRaises(ValueError):
            DictionaryRootedGraph({}, [1])

    def test_edge_list_rooted_graph_validation(self):
        with self.assertRaises(TypeError):
            EdgeListRootedGraph()
        with self.assertRaises(TypeError):
            EdgeListRootedGraph([(1, 2)], None)
        with self.assertRaises(TypeError):
            EdgeListRootedGraph(None, [1])
        with self.assertRaises(TypeError):
            EdgeListRootedGraph([[1, 2]], [1])
        with self.assertRaises(ValueError):
            EdgeListRootedGraph([(1, 2, 3)], [1])
        with self.assertRaises(ValueError):
            EdgeListRootedGraph([(1, 2)], [])
        with self.assertRaises(ValueError):
            EdgeListRootedGraph([], [1])

    def test_bfs_argument_validation(self):
        with self.assertRaises(TypeError):
            breadth_first_traversal(None)
        with self.assertRaises(TypeError):
            breadth_first_traversal({1: [2]})

    def test_bfs_results(self):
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

    def test_edge_list_from_file(self):
        fixture = Path(__file__).parent / "fixtures" / "sample_graph.txt"
        loaded = EdgeListRootedGraph.from_file(fixture)
        self.assertEqual(loaded.roots(), [1, 3])
        self.assertEqual(breadth_first_traversal(loaded), {1, 2, 3, 4})

    def test_edge_list_from_file_invalid(self):
        with self.assertRaises(FileNotFoundError):
            EdgeListRootedGraph.from_file("does_not_exist.txt")

        with tempfile.TemporaryDirectory() as tmpdir:
            bad_file = Path(tmpdir) / "bad.txt"
            bad_file.write_text("1 3 #roots\n1 2 3\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                EdgeListRootedGraph.from_file(bad_file)

            empty_file = Path(tmpdir) / "empty.txt"
            empty_file.write_text("# only a comment\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                EdgeListRootedGraph.from_file(empty_file)

    def test_person_self_relation_deduplication(self):
        g_dict = DictionaryRootedGraph(
            {Person("a", "b"): [Person("a", "b")]},
            [Person("a", "b")],
        )
        g_edges = EdgeListRootedGraph(
            [(Person("a", "b"), Person("a", "b"))],
            [Person("a", "b")],
        )
        self.assertEqual(breadth_first_traversal(g_dict), {Person("a", "b")})
        self.assertEqual(len(breadth_first_traversal(g_dict)), 1)
        self.assertEqual(breadth_first_traversal(g_edges), {Person("a", "b")})
        self.assertEqual(len(breadth_first_traversal(g_edges)), 1)

    def test_person_knows_graph(self):
        alice = Person("Alice", "Dupont")
        bob = Person("Bob", "Martin")
        charlie = Person("Charlie", "Durand")
        diana = Person("Diana", "Moreau")

        g = DictionaryRootedGraph(
            {
                alice: [bob, charlie],
                bob: [Person("Charlie", "Durand")],
                diana: [alice],
            },
            [Person("Alice", "Dupont")],
        )
        result = breadth_first_traversal(g)
        self.assertEqual(result, {alice, bob, charlie})
        self.assertNotIn(diana, result)

    def test_bfs_search_nbits(self):
        nbits = NBits(10, [0])
        target, visited = bfs_search(nbits, lambda x: x == 5)
        self.assertEqual(target, 5)
        self.assertIn(5, visited)
        self.assertLess(len(visited), 1024)

    def test_bfs_search_not_found(self):
        nbits = NBits(3, [0])
        target, visited = bfs_search(nbits, lambda x: x == 99)
        self.assertIsNone(target)
        self.assertEqual(visited, set(range(8)))

    def test_hanoi_reachability_and_trace(self):
        hanoi3 = Hanoi(3)
        self.assertEqual(len(breadth_first_traversal(hanoi3)), 3**3)

        tracer = ParentTracer(hanoi3)
        goal = HanoiConfig(((), (), (3, 2, 1)))
        target, _ = bfs_search(tracer, lambda c: c == goal)
        trace = tracer.get_trace(target)
        self.assertEqual(target, goal)
        self.assertEqual(len(trace) - 1, 2**3 - 1)
        self.assertEqual(trace[0], HanoiConfig(((3, 2, 1), (), ())))
        self.assertEqual(trace[-1], goal)


if __name__ == "__main__":
    unittest.main()
