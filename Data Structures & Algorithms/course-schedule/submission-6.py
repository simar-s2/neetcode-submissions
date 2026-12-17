class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # topological sort
        # we start off with all nodes with indegree of 0 in a queue
        # we pop from the queue while there are elements in the q
        # then for each neighbor we subtract the indegree
        # if the indegree is 0 we add it to the q
        # once all elements have been processed
        # we can use a counter to keep track of how many elements we processed
        # if that is equal to numCourses that means we completed all of them
        indegree = [0] * numCourses
        neighbors = [[] for i in range(numCourses)]
        # [[], [], [] ... []]
        for crs, prereq in prerequisites:
            indegree[crs] += 1
            neighbors[prereq].append(crs)
        
        q = deque(crs for crs in range(numCourses) if indegree[crs] == 0)

        finish = 0        
        while q:
            node = q.popleft()

            finish += 1

            for nei in neighbors[node]:
                indegree[nei] -= 1
                if indegree[nei] == 0: q.append(nei)

        return True if finish == numCourses else False
