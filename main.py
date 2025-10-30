# main.py
from collections import deque
from network_data import get_energy_network

# Edmonds-Karp Algorithm
def bfs(graph, source, sink, parent):
    visited = {node: False for node in graph}
    queue = deque([source])
    visited[source] = True

    while queue:
        u = queue.popleft()
        for v, capacity in graph[u].items():
            if not visited[v] and capacity > 0:
                visited[v] = True
                parent[v] = u
                if v == sink:
                    return True
                queue.append(v)
    return False


def edmonds_karp(graph, source, sink):
    parent = {}
    max_flow = 0

    while bfs(graph, source, sink, parent):
        # Find minimum residual capacity along the path
        path_flow = float('inf')
        s = sink
        while s != source:
            path_flow = min(path_flow, graph[parent[s]][s])
            s = parent[s]

        # Update residual capacities
        v = sink
        while v != source:
            u = parent[v]
            graph[u][v] -= path_flow
            graph[v].setdefault(u, 0)
            graph[v][u] += path_flow
            v = parent[v]

        max_flow += path_flow

    return max_flow


if __name__ == "__main__":
    graph = get_energy_network()
    source, sink = 'S', 'T'

    print("🌍 Renewable Energy Transmission Network:")
    for u in graph:
        for v, cap in graph[u].items():
            print(f"  {u} → {v} : capacity {cap}")

    max_flow = edmonds_karp(graph, source, sink)
    print(f"\n⚡ Maximum renewable energy flow from {source} to {sink} = {max_flow} units")
