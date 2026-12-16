import unittest

from z2mc.examples import Hanoi, HanoiConfig, NBits, Person
from z2mc.graphs import DictionaryRootedGraph, EdgeListRootedGraph, ParentTracer
from z2mc.traversal import bfs_search, breadth_first_traversal


class TestExamples(unittest.TestCase):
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
        self.assertNotIn(5, visited)
        self.assertLess(len(visited), 1024)

    def test_bfs_search_nbits_not_found(self):
        nbits = NBits(3, [0])
        target, visited = bfs_search(nbits, lambda x: x == 99)
        self.assertIsNone(target)
        self.assertEqual(visited, set(range(8)))

    def test_nbits_and_hanoi_reject_invalid_n(self):
        with self.assertRaises(ValueError):
            NBits(0, [0])
        with self.assertRaises(ValueError):
            NBits(True, [0])
        with self.assertRaises(ValueError):
            Hanoi(0)
        with self.assertRaises(ValueError):
            Hanoi(True)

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
