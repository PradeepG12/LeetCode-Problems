from collections import defaultdict, deque

# class UnDirectGraph:
#     def __init__(self):
#         self.adj_list = {}

#     def add_node(self, node):
#         if node not in self.adj_list:
#             self.adj_list[node] = []

#     def add_edge(self, u, v):
#         self.add_node(u)
#         self.add_node(v)
#         self.adj_list[u].append(v)
#         self.adj_list[v].append(u)

#     def display(self):
#         for node in self.adj_list:
#             print(f"{node} : {self.adj_list[node]}")

# class DirectGraph:
#     def __init__(self):
#         self.graph = defaultdict(list)
    
#     def add_edge(self, u, v):
#         self.graph[u].append(v)

#     def display(self):
#         print(self.graph)
#         for node in self.graph:
#             print(f"{node} points to {self.graph[node]}")
    
# def bfs(graph, start):
    
#     n = len(graph)
#     distance = [-1] * n
#     queue = deque([start])
#     distance[start] = 0
#     while queue:
#         node = queue.popleft()
#         print(node)
#         for neighbor in graph[node]:
#             if distance[neighbor] == -1:
#                 distance[neighbor] = distance[node]+1
#                 queue.append(neighbor) 
#     print(distance)

# graph = {
#     0: [1],
#     1:[2],
#     2:[3],
#     3:[],
# }
# bfs(graph, 0)

# class Graph:
#     def __init__(self, graph):
#         self.graph = defaultdict(list)
#         for key, val in graph:
#             self.graph[key] = val
#             pass
    
# def create(dictionary):
#     graph = defaultdict(list)
#     print(dictionary)
#     for key, val in dictionary.items():
#         print(key, val)
#         graph[key] = val
#     return graph
# graph = {
#     'A': ['B', 'C'],
#     'B': ['D'],
#     'C': ['D'],
#     'D': []
# }
# print(create(graph))


class Graph:
    def __init__(self, graph):
        self.graph = defaultdict(list)
        for key, val in graph.items():
            self.graph[key] = val

    def show(self):
        print(self.graph)

    def bfs(self, start):
        visited = set()
        result = []
        queue = deque([start])
        # queue.append()
        while queue:
            node = queue.popleft()
            if node not in visited:
                visited.add(node)
                result.append(node)
            for new_node in self.graph[node]:
                if new_node not in visited:
                    queue.append(new_node)
        return result

    def detectCycle(self, start):
        visited = set()
        queue = deque([(start,None)])
        while queue:
            node, parent = queue.popleft()
            if node not in visited:
                visited.add(node)
            for new_node in self.graph[node]:
                if new_node not in visited:
                    queue.append((new_node, node))
                else:
                    if new_node != parent:
                        return True
        return False

dict = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["C", "B"],
}
g = Graph(dict)
g.show()
bfs = g.bfs(start="A")
print("BFS : ",bfs)
print(g.detectCycle(start="A"))
