class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # adj list
        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        visit = [False] * (len(edges) + 1)
        cycle = set()
        start = -1

        def dfs(node, parent):
            nonlocal start
            if visit[node]:
                start = node
                return True
            
            visit[node] = True

            for neighbor in adj[node]:
                if neighbor == parent:
                    continue
                if dfs(neighbor, node):
                    if start != -1:
                        cycle.add(node)
                    if start == node:
                        start = -1
                    return True

            return False

        dfs(1, -1)

        for u, v in reversed(edges):
            if u in cycle and v in cycle:
                return [u, v]

        return []