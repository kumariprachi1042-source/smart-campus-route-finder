
import unittest
from campus_graph import CAMPUS_GRAPH, dijkstra

class TestDijkstra(unittest.TestCase):

    def test_shortest_path(self):
        distance, path = dijkstra(
            CAMPUS_GRAPH,
            "Main Gate",
            "Library"
        )

        self.assertEqual(distance, 270)
        self.assertEqual(
            path,
            ["Main Gate", "Academic Block", "Library"]
        )

    def test_same_location(self):
        distance, path = dijkstra(
            CAMPUS_GRAPH,
            "Library",
            "Library"
        )

        self.assertEqual(distance, 0)
        self.assertEqual(path, ["Library"])

if __name__ == "__main__":
    unittest.main()


