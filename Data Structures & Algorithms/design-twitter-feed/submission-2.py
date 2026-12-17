class Twitter:
    def __init__(self):
        self.tweets = defaultdict(list)
        self.adj = defaultdict(set)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append([self.time, tweetId])
        self.time -= 1
        
    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        minHeap = []
        self.adj[userId].add(userId)
        
        for followeeId in self.adj[userId]:
            if followeeId in self.tweets:
                index = len(self.tweets[followeeId]) - 1
                time, tweetId = self.tweets[followeeId][index]
                heapq.heappush(minHeap, [time, tweetId, followeeId, index - 1])
            
        while minHeap and len(res) < 10:
            time, tweetId, followeeId, index = heapq.heappop(minHeap)
            res.append(tweetId)
            if index >= 0:
                time, tweetId = self.tweets[followeeId][index]
                heapq.heappush(minHeap, [time, tweetId, followeeId, index - 1])
            
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.adj[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.adj[followerId]:
            self.adj[followerId].remove(followeeId)
