class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # create an adj list
        # res array with courses in order of taking
        # if the len(res) == numCourses then we are good
        # if not then we did not complete all of the courses
        # [0, 0, ... 0]
        indegree = [0] * numCourses
        # [[], [], ... []]
        adj = [[] for i in range(numCourses)]

        for course, prereq in prerequisites:
            indegree[course] += 1
            adj[prereq].append(course)
        
        queue = deque(course for course in range(numCourses) if indegree[course] == 0)
        res = []
        while queue:
            course = queue.popleft()

            res.append(course)
            for nei in adj[course]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    queue.append(nei)

        return res if len(res) == numCourses else []