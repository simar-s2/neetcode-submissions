class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # create an adjacency list
        # a list with all of the nodes and their connections
        # then loop through it find out if there are 
        # [[1,2],[1,3],[3,4],[2,4]]
        # adj =
        # [1: 2, 3]
        # [2: 4]
        # [3: 4]
        # run dfs on the adj list using a seen set
        # if we see the node twice we have a loop 
        # then we can run through edges and find the 
        # last edge that completes the loop using seen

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
                    if node == start:
                        start = -1
                    return True
            return False
                
        dfs(1, -1)

        for u, v in reversed(edges):
            if u in cycle and v in cycle:
                return [u, v]

        return []
   