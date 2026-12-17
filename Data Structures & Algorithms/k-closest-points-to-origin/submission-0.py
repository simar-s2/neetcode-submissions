class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # iterate through points and add them to the min heap
        # iterate again using for loop until you pop k elements
        min_heap = []
        for point in points:
            dist = point[0]**2 + point[1]**2
            heapq.heappush(min_heap, [dist, point])
        
        heapq.heapify(min_heap)
        ret = []

        for i in range(k):
            ret.append(heapq.heappop(min_heap)[1])

        return ret
