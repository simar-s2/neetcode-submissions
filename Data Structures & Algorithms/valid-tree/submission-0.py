class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        preMap = {i:[] for i in range(n)}
        for node1, node2 in edges:
            preMap[node1].append(node2)
            preMap[node2].append(node1)

        visiting = set()
        def dfs(node, prev):
            if node in visiting:
                return False

            visiting.add(node)
            for c in preMap[node]:
                if c == prev:
                    continue
                if not dfs(c, node):
                    return False
            
            return True
        
        return dfs(0, -1) and n == len(visiting)

            

            


        # for i in range(n):
        #     if not dfs(i):
        #         return False
        
        # return True
