from collections import deque

class Graph:
    def __init__(self):
        self.adj_list = {}

    def add_edge(self, u, v, weight):
        if u not in self.adj_list:
            self.adj_list[u] = []
        self.adj_list[u].append((v, weight))

    def bfs(self, start_node):
        visited = set()
        queue = deque([start_node])
        order = []
        visited.add(start_node)
        
        while queue:
            u = queue.popleft()
            order.append(u)
            for v, weight in self.adj_list.get(u, []):
                if v not in visited:
                    visited.add(v)
                    queue.append(v)
        return order

    def dfs(self, start_node):
        visited = set()
        order = []
        self._dfs_util(start_node, visited, order)
        return order

    def _dfs_util(self, u, visited, order):
        visited.add(u)
        order.append(u)
        for v, weight in self.adj_list.get(u, []):
            if v not in visited:
                self._dfs_util(v, visited, order)

                # --- Graph Demonstration ---
if __name__ == "__main__":
    g = Graph()
    # Building a directed weighted graph
    # (u, v, weight)
    g.add_edge("A", "B", 4)
    g.add_edge("A", "C", 2)
    g.add_edge("B", "D", 5)
    g.add_edge("C", "D", 8)
    g.add_edge("D", "E", 3)

    print("BFS Order starting from A:", g.bfs("A"))
    print("DFS Order starting from A:", g.dfs("A"))