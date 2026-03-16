#!/usr/bin/env python3
"""Dominator tree via semi-NCA (simplified Lengauer-Tarjan)."""
from collections import deque

def dominator_tree(n, adj, root):
    """Returns idom[v] = immediate dominator of v, idom[root] = -1."""
    # BFS ordering
    order = []; visited = [False]*n; parent = [-1]*n
    q = deque([root]); visited[root] = True
    while q:
        u = q.popleft(); order.append(u)
        for v in adj[u]:
            if not visited[v]: visited[v]=True; parent[v]=u; q.append(v)
    idx = [0]*n
    for i, u in enumerate(order): idx[u] = i
    idom = [-1]*n; idom[root] = root
    changed = True
    while changed:
        changed = False
        for u in order[1:]:
            preds = [v for v in range(n) if u in adj.get(v, adj[v]) if idom[v] != -1] if isinstance(adj, dict) else [v for v in range(n) if any(w == u for w in adj[v]) and idom[v] != -1]
            if not preds: continue
            new_idom = preds[0]
            for p in preds[1:]:
                a, b = new_idom, p
                while a != b:
                    while idx[a] > idx[b]: a = idom[a]
                    while idx[b] > idx[a]: b = idom[b]
                new_idom = a
            if idom[u] != new_idom: idom[u] = new_idom; changed = True
    idom[root] = -1
    return idom

def main():
    adj = [[1,2],[3],[3],[4],[]]
    idom = dominator_tree(5, adj, 0)
    print(f"idom: {idom}")

if __name__ == "__main__": main()
