# Graph
class Graph:
    def __init__(self, directed=False):
        self.graph = {}
        self.directed = directed

    def add_vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, u, v, weight=1):
        self.add_vertex(u)
        self.add_vertex(v)
        self.graph[u].append((v, weight))
        if not self.directed:
            self.graph[v].append((u, weight))

    def remove_edge(self, u, v):
        self.graph[u] = [edge for edge in self.graph[u] if edge[0] != v]
        if not self.directed:
            self.graph[v] = [edge for edge in self.graph[v] if edge[0] != u]

    def remove_vertex(self, vertex):
        self.graph.pop(vertex, None)
        for edges in self.graph.values():
            edges[:] = [edge for edge in edges if edge[0] != vertex]

    def display(self):
        for vertex, edges in self.graph.items():
            print(f"{vertex} -> {edges}")

    def neighbors(self, vertex):
        return [v for v, _ in self.graph.get(vertex, [])]

    def degree(self, vertex):
        return len(self.graph.get(vertex, []))

    def has_path(self, start, end, visited=None):
        if visited is None:
            visited = set()
        if start == end:
            return True
        visited.add(start)
        for neighbor, _ in self.graph.get(start, []):
            if neighbor not in visited and self.has_path(neighbor, end, visited):
                return True
        return False

# Create an undirected graph
g = Graph()
# Add edges
g.add_edge("A", "B")
g.add_edge("A", "C")
g.add_edge("B", "D")
g.add_edge("C", "D")
g.add_edge("D", "E")
# Display graph
g.display()
# Show neighbors
print("Neighbors of D:", g.neighbors("D"))
# Degree of a node
print("Degree of A:", g.degree("A"))
# Path check
print("Path from A to E:", g.has_path("A", "E"))
print("Path from A to Z:", g.has_path("A", "Z"))  # Should be False
