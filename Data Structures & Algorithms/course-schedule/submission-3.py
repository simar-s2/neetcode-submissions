class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj_list = {i: [] for i in range(numCourses)}

        for crs, pre in prerequisites:
            adj_list[crs].append(pre)

        visiting = set()

        def dfs(crs):
            if adj_list[crs] == []:
                return True
            if crs in visiting:
                return False
            
            visiting.add(crs)
            for pre in adj_list[crs]:
                if not dfs(pre):
                    return False

            visiting.remove(crs)
            adj_list[crs] = []
            return True
        
        for crs, pre in prerequisites:
            if not dfs(crs):
                return False
        
        return True