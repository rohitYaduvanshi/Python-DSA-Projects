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

---

## 🏢 Company-Wise Practice Sheet (Service + Product Companies)

| LC # | Question Name | Difficulty | Service Companies | Product Companies | Where to Practice |
|---|---|---|---|---|---|
| **LC 733** | Flood Fill | Easy | TCS, Infosys | Amazon, Microsoft | LeetCode / GFG |
| **LC 200** | Number of Islands | Medium | TCS Prime, Infosys PP | Amazon, Google, Microsoft | LeetCode / NeetCode 150 |
| **LC 133** | Clone Graph | Medium | — | Meta, Google, Amazon | LeetCode / NeetCode 150 |
| **LC 207** | Course Schedule (Topo Sort / Cycle) | Medium | Infosys PP | Amazon, Google, Uber | LeetCode / NeetCode 150 |
| **LC 743** | Network Delay Time (Dijkstra) | Medium | — | Google, Amazon | LeetCode / NeetCode 150 |
| **LC 127** | Word Ladder | Hard | — | Amazon, Google, Meta | LeetCode / NeetCode 150 |
