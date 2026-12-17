class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # so we make an adjacency list
        # dfs over all of the nodes starting at the first edge
        # keep track of all visited nodes in the visit set
        # if we find a cycle then we stop
        # then we check if the edges contains the last two points, if so we remove that edge
        # else we keep iterating backwards over edges to find the last two points
        # return the list of the two points
        n = len(edges)
        parent = list(range(n + 1))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(x, y):
            p1, p2 = find(x), find(y)
            if p1 == p2:
                return False
            parent[p2] = p1
            return True

        for x, y in edges:
            if not union(x, y):
                return [x, y]
            

