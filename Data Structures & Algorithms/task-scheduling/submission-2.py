class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # we have a maxheap and queue
        # maxheap keeping track of the items still left
        # queue contains the items with corresponding time left to be scheduled
        # while q or maxheap we keep iterating since we still have items either waiting to be
        # scheduled or to be scheduled
        # if maxheap then pop and add 1 to the value 
        # else get the time from the last value of the queue
        # 

        count = Counter(tasks)
        max_heap = [-cnt for cnt in count.values()]
        heapq.heapify(max_heap)
        q = deque()
        time = 0

        while q or max_heap:
            time += 1
            if not max_heap:
                time = q[0][1]
            else:
                cnt = 1 + heapq.heappop(max_heap)
                if cnt:
                    q.append([cnt, time + n])
            if q and time == q[0][1]:
                heapq.heappush(max_heap, q.popleft()[0])
        
        return time





