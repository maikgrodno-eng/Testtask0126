from sys import stdin
from collections import deque


def main():
    n, m = map(int, stdin.readline().split())
    graph = [[] for _ in range(n + 1)]
    edges = []

    for _ in range(m):
        a, b = map(int, stdin.readline().split())
        graph[a].append(b)
        graph[b].append(a)
        edges.append((a, b))

    INF = 10 ** 9
    answer = INF


    def bfs_without_edge(start, end, forbidden_a, forbidden_b):
        dist = [-1] * (n + 1)
        dist[start] = 0
        q = deque([start])

        while q:

            u = q.popleft()
            for v in graph[u]:
                if (u == forbidden_a and v == forbidden_b) or (u == forbidden_b and v == forbidden_a):
                    continue
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    if v == end:
                        return dist[v]
                    q.append(v)
        return -1

    for a, b in edges:
        dist = bfs_without_edge(a, b, a, b)
        if dist != -1:
            answer = min(answer, dist + 1)

    if answer == INF:
        print(-1)

    else:
        print(answer)

if __name__ == "__main__":
    main()