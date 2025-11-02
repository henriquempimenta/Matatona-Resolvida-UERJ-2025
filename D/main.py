import heapq

class Graph:
    def __init__(self, size: int):
        self.adj: list[list[int]] = [[0 for _ in range(size + 1)] for _ in range(size + 1)]
        self.size = size

    def insert(self, u: int, v: int, cap: int):
        self.adj[u][v] = max(self.adj[u][v], cap)
        self.adj[v][u] = self.adj[u][v]

    def get(self, u) -> list[tuple[int, int]]:
        return [(self.adj[u][v], v) for v in range(self.size + 1) if self.adj[u][v] > 0]

    def travel(self, start: int, end: int) -> int:
        visited: set[int] = set()
        maxHeap: list[tuple[int, int]] = [(-c, v) for c, v in self.get(start)] # I'm using a minHeap of negative values
        heapq.heapify(maxHeap)
        while maxHeap:
            cap, vert = heapq.heappop(maxHeap)
            if vert in visited:
                continue
            visited.add(vert)
            if vert == end:
                return -cap
            for cap1, vert1 in self.get(vert):
                if vert1 in visited:
                    continue
                maxHeap.append((max(-cap1, cap), vert1))
                heapq.heapify(maxHeap)
        return -1

INF = 1 << 32

if __name__ == '__main__':
    t = int(input())

    for _ in range(t):
        size, e = tuple(map(int, input().split()))
        g = Graph(size)

        for _ in range(e):
            u, v, c = tuple(map(int, input().split()))
            g.insert(u, v, c)
 
        best = 1 << 32
        for i in range(2, size+1):
            best = min(best, g.travel(1, i))
        print(best)
        