
import networkx as nx
import math
from heapq import heappush, heappop

def read_graph_from_csv(path):
    import csv
    G = nx.DiGraph()
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            o = row['origin'].strip()
            d = row['destination'].strip()
            w = float(row['time_min'])
            G.add_node(o)
            G.add_node(d)
            # Since streets are usually bidirectional, add both directions if not already present
            G.add_edge(o, d, weight=w)
            if not G.has_edge(d, o):
                G.add_edge(d, o, weight=w)
    return G

def heuristic_euclidean(node_a, node_b, coords):
    # coords: dict node -> (lat, lon)
    if node_a not in coords or node_b not in coords:
        return 0
    (la, lo) = coords[node_a]
    (lb, lob) = coords[node_b]
    # approximate euclidean on lat/lon (fine for small areas)
    return math.hypot(la - lb, lo - lob) * 111000  # approx meters -> but weights are in minutes; we will scale later

def a_star(G, start, goal, coords=None):
    # A* using time weights in graph. If coords provided, we convert heuristic to minutes by scaling.
    open_set = []
    heappush(open_set, (0, start))
    came_from = {}
    gscore = {node: float('inf') for node in G.nodes()}
    gscore[start] = 0
    fscore = {node: float('inf') for node in G.nodes()}
    fscore[start] = 0
    while open_set:
        _, current = heappop(open_set)
        if current == goal:
            # reconstruct path
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            path.reverse()
            return path, gscore[goal]
        for nbr in G.neighbors(current):
            tentative_g = gscore[current] + G[current][nbr].get('weight', 1)
            if tentative_g < gscore[nbr]:
                came_from[nbr] = current
                gscore[nbr] = tentative_g
                h = 0
                if coords:
                    # convert heuristic meters to minutes using rough speed (e.g., 500 m/min ~ 30 km/h -> unrealistic but it's a scale)
                    meters = heuristic_euclidean(nbr, goal, coords)
                    h = meters / 500.0  # minutes heuristic
                fscore[nbr] = tentative_g + h
                heappush(open_set, (fscore[nbr], nbr))
    return None, float('inf')

def bfs(G, start, goal):
    from collections import deque
    q = deque([start])
    came_from = {start: None}
    while q:
        node = q.popleft()
        if node == goal:
            path = []
            cur = node
            while cur is not None:
                path.append(cur)
                cur = came_from[cur]
            return path[::-1]
        for nbr in G.neighbors(node):
            if nbr not in came_from:
                came_from[nbr] = node
                q.append(nbr)
    return None

def dfs(G, start, goal):
    visited = set()
    stack = [(start, [start])]
    while stack:
        node, path = stack.pop()
        if node == goal:
            return path
        if node in visited: continue
        visited.add(node)
        for nbr in G.neighbors(node):
            if nbr not in visited:
                stack.append((nbr, path + [nbr]))
    return None

def plot_graph(G, path=None, output_path='outputs/graph.png'):
    import matplotlib.pyplot as plt
    pos = nx.spring_layout(G, seed=42)
    plt.figure(figsize=(6,6))
    nx.draw(G, pos, with_labels=True, node_size=500)
    # draw edge labels (weights)
    edge_labels = {(u,v): f"{d['weight']:.0f}" for u,v,d in G.edges(data=True)}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
    if path:
        # highlight path edges
        path_edges = list(zip(path, path[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, width=3)
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
