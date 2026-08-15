class GraphColor:
    def __init__(self):
        self.vertices = 0
        self.colors = 0
        self.graph = []
        self.assignment = []
    def colorGraph(self, graph, k):
        self.vertices = len(graph)
        self.colors = k
        self.graph = graph
        self.assignment = [0] * self.vertices
        if self.solve(0):
            print("Coloring Possible with", self.colors, "Colors")
            print("Color Assignment:", self.assignment)
        else:
            print("Coloring Not Possible with", self.colors, "Colors")
    def solve(self, vertex):
        if vertex == self.vertices:
            return True
        for color in range(1, self.colors + 1):
            if self.isSafe(vertex, color):
                self.assignment[vertex] = color
                if self.solve(vertex + 1):
                    return True
                self.assignment[vertex] = 0
        return False

    def isSafe(self, vertex, color):
        for i in range(self.vertices):
            if self.graph[vertex][i] == 1:
                if self.assignment[i] == color:
                    return False

        return True
N, M, K = map(int, input().split())
graph = [[0] * N for _ in range(N)]
for _ in range(M):
    u, v = map(int, input().split())
    graph[u][v] = 1
    graph[v][u] = 1
gc = GraphColor()
gc.colorGraph(graph, K)