
import unittest
from campus_graph import CampusGraph

class TestDijkstra(unittest.TestCase):

    def test_shortest_path(self):
        graph = CampusGraph()
        graph.add_edge("A", "B", 4)
        graph.add_edge("B", "C", 3)
        graph.add_edge("A", "C", 10)

        distance, path = graph.dijkstra("A", "C")

        self.assertEqual(distance, 7)
        self.assertEqual(path, ["A", "B", "C"])

if __name__ == "__main__":
    unittest.main()
  
