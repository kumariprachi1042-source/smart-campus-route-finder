"""Campus graph and Dijkstra shortest-path implementation.

Each location is a vertex. Each walkway is an undirected, weighted edge.
The weight represents an example walking distance in metres.
"""
import heapq

LOCATIONS = [
    "Main Gate",
    "Academic Block",
    "Library",
    "Computer Lab",
    "Canteen",
    "Auditorium",
    "Sports Ground",
]

# Adjacency list: {location: [(neighbor, distance_in_metres), ...]}
CAMPUS_GRAPH = {
    "Main Gate": [
        ("Academic Block", 180),
        ("Canteen", 250),
    ],
    "Academic Block": [
        ("Main Gate", 180),
        ("Library", 90),
        ("Computer Lab", 120),
        ("Auditorium", 210),
    ],
    "Library": [
        ("Academic Block", 90),
        ("Computer Lab", 70),
        ("Sports Ground", 300),
    ],
    "Computer Lab": [
        ("Academic Block", 120),
        ("Library", 70),
        ("Canteen", 160),
    ],
    "Canteen": [
        ("Main Gate", 250),
        ("Computer Lab", 160),
        ("Auditorium", 140),
        ("Sports Ground", 280),
    ],
    "Auditorium": [
        ("Academic Block", 210),
        ("Canteen", 140),
        ("Sports Ground", 190),
    ],
    "Sports Ground": [
        ("Library", 300),
        ("Canteen", 280),
        ("Auditorium", 190),
    ],
}


def dijkstra(graph, start, goal):
    """Return (shortest_distance, path); return (inf, None) if unreachable.

    Uses a min-heap priority queue. All edge weights must be non-negative.
    """
    if start not in graph or goal not in graph:
        return float("inf"), None

    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    distances[start] = 0
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        # Ignore an outdated heap entry.
        if current_distance > distances[current_node]:
            continue

        if current_node == goal:
            break

        for neighbor, weight in graph[current_node]:
            if weight < 0:
                raise ValueError("Dijkstra's algorithm requires non-negative weights.")

            new_distance = current_distance + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_node
                heapq.heappush(priority_queue, (new_distance, neighbor))

    if distances[goal] == float("inf"):
        return float("inf"), None

    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = previous[node]
    path.reverse()
    return distances[goal], path
