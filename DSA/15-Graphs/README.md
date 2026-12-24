# 15 — Graphs (BFS, DFS, Topological Sort & Shortest Path)

---

## 1. Graph Kya Hai & Python Mein Kaise Represent Karein?

- Nodes (**Vertices `V`**) aur connections (**Edges `E`**) — social networks, Google Maps, course prerequisites sab graphs hain!
- **Python Representation:** **Adjacency List** (`dict` of lists: `graph = {0: [1, 2], 1: [3]}`) sabse memory-efficient (`O(V + E)`) hai.

---

## 2. Core Patterns & When to Use Which

1. **BFS (Queue) — `O(V + E)`:** Unweighted graph / grid mein **Shortest Path** ya **Minimum Steps** (e.g., Number of Islands, Rotting Oranges).
2. **DFS (Recursion) — `O(V + E)`:** Connected components, Cycle detection, All paths explore karna.
3. **Topological Sort (Kahn's BFS with `indegree`):** Task scheduling / Course prerequisites (Directed Acyclic Graph).
4. **Dijkstra (Min-Heap `heapq`):** Weighted graph mein shortest path (non-negative weights).

```python
from collections import deque

def bfs_shortest_dist(graph, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        node = q.popleft()
        for nei in graph.get(node, []):
            if nei not in dist:
                dist[nei] = dist[node] + 1
                q.append(nei)
    return dist
```

---

## 3. Top Interview Questions (Easy → Hard)
1. **Easy:** Find if Path Exists, Flood Fill.
2. **Medium:** Number of Islands, Clone Graph, Course Schedule (Cycle/Topo Sort), Rotting Oranges.
3. **Hard:** Word Ladder, Network Delay Time (Dijkstra).

---

## 🎤 How To Explain in an Interview (Speakable English Lines)
- **BFS vs DFS:** *"Since the graph is unweighted and we want the shortest path (or minimum steps), I'll use BFS with a queue and a `visited` set in O(V + E) time. For exploring connected components or cycles, I'll use DFS."*
- **Topological Sort:** *"Because this is a dependency ordering problem on a DAG, I'll track in-degrees and use Kahn's BFS algorithm in O(V + E) time."*
