import tempfile
import unittest
from pathlib import Path

from z2mc.graphs import (
    DictionaryRootedGraph,
    EdgeListRootedGraph,
    ParentTracer,
    RootedGraph,
)
from z2mc.traversal import bfs_search, breadth_first_traversal


class TestRootedGraphs(unittest.TestCase):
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


class TestParentTracer(unittest.TestCase):
    def test_invalid_operand(self):
        with self.assertRaises(TypeError):
            ParentTracer("not a graph")

    def test_cycle_back_to_root_preserves_root_trace(self):
        graph = DictionaryRootedGraph({1: [2], 2: [1, 3]}, [1])
        tracer = ParentTracer(graph)
        target, _ = bfs_search(tracer, lambda v: v == 3)
        self.assertEqual(target, 3)
        self.assertEqual(tracer.get_trace(3), [1, 2, 3])
        self.assertEqual(tracer.get_trace(1), [1])

    def test_unreachable_or_none_target_returns_empty_trace(self):
        graph = DictionaryRootedGraph({1: [2]}, [1])
        tracer = ParentTracer(graph)
        target, _ = bfs_search(tracer, lambda v: v == 99)
        self.assertIsNone(target)
        self.assertEqual(tracer.get_trace(target), [])
        self.assertEqual(tracer.get_trace(99), [])


if __name__ == "__main__":
    unittest.main()
