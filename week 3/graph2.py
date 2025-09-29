# Graph

class Graph:
    def __init__(self,edges):
        self.edges = edges
        self.graph_dict = {}
        for start,end in self.edges:
            if start in self.graph_dict:
                self.graph_dict[start].append(end)
            else:
                self.graph_dict[start] = [end]
        print(f"Graph Dictionary:{self.graph_dict}")

    
    def add_vertex(self,vertex):
        if vertex not in self.graph_dict:
            self.graph_dict[vertex] = []
            print("Vertex added.")
        else:
            print("Vertex already exist.")
    
    def add_edge(self,start,end):
        if start in self.graph_dict:
            self.graph_dict[start].append(end)
        else:
            self.graph_dict[start] = [end]

        if end not in self.graph_dict:
            self.graph_dict[end] = []

        print(f"Edge {start}->{end} added.")

    def get_paths(self,start,end,path=[]):
        path = path + [start]
        if start==end:
            return [path]
        if start not in self.graph_dict:
            return None
        
        paths = []
        for node in self.graph_dict[start]:
            if node not in path:
                new_paths = self.get_paths(node,end,path)
                for p in new_paths:
                    paths.append(p)
        return paths
    
    def shortest_path(self,start,end):
        all_paths = self.get_paths(start,end)
        if not all_paths:
            return None
        shortest = min(all_paths, key=len)
        return shortest
    
    def has_path(self,start,end):
        return bool(self.get_paths(start,end))
    
    def delete_edge(self,start,end):
        if start in self.graph_dict and end in self.graph_dict[start]:
            self.graph_dict[start].remove(end)
            print(f"Edge {start}->{end} deleted.")
        else:
            print("Edge does not exist.")

    def delete_vertex(self,vertex):
        if vertex not in self.graph_dict:
            print("Vertex does not exist.")
            return
        
        del self.graph_dict[vertex]
        
        for key in self.graph_dict:
            if vertex in self.graph_dict[key]:
                self.graph_dict[key].remove(vertex)
        print(f"Vertex {vertex} and all edges are removed.")
    
    def display(self):
        for vertex in self.graph_dict:
            print(f"{vertex}->{self.graph_dict[vertex]}")
    
r = [
    ('A','B'),('A','C'),('B','C'),('B','D'),('C','D'),('D','E'),('E','F'),('E','G'),('F','G'),('G','H')
    ]
g_routes  = Graph(r)
g_routes.display()
g_routes.add_edge('A','E')
g_routes.add_edge('F','H')

g_routes.add_vertex('G')
g_routes.display()
start = 'A'
end = 'D'
print(f"is there route available from {start} to {end}:",g_routes.has_path(start,end))
print(f"All paths from {start} to {end} are:",g_routes.get_paths(start,end))
print(f"Shortest path from {start} to {end} is:",g_routes.shortest_path(start,end))

g_routes.delete_edge('B',"D")
g_routes.display()
g_routes.delete_vertex('D')
g_routes.display()