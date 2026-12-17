class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # we have a maxheap 
        # we have queue
        # while q or maxh we keep iterating
        # if maxheap then pop and add 1
        # add to queue

        count = Counter(tasks)
        max_heap = [-cnt for cnt in count.values()]
        heapq.heapify(max_heap)
        q = deque()
        time = 0

        while max_heap or q:
            time += 1
            if max_heap:
                cnt = 1 + heapq.heappop(max_heap)
                if cnt:
                    q.append([cnt, time + n])
            else:
                time = q[0][1]
            if q and q[0][1] == time:
                heapq.heappush(max_heap, q.popleft()[0])

        return time
                


