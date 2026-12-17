class Solution:
    def findOrder(self, numCourses, prerequisites):
        res = []
        adj = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            adj[crs].append(pre)
        
        visiting = set()  # currently in path
        visited  = set()  # fully completed
        
        def dfs(crs):
            if crs in visiting: return False  # cycle
            if crs in visited:  return True   # already processed
            
            visiting.add(crs)
            for pre in adj[crs]:
                if not dfs(pre):
                    return False
            visiting.remove(crs)
            visited.add(crs)
            res.append(crs)
            return True
        
        for crs in range(numCourses):
            if not dfs(crs):
                return []
        
        return res