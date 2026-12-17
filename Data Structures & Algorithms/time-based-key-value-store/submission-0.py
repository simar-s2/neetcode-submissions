class TimeMap:

    def __init__(self):
        self.key_store = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.key_store[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        # simple binary search on this and return
        l, r = 0, len(self.key_store[key]) - 1
        res = ""

        while l <= r:
            m = (l + r) // 2
            if self.key_store[key][m][0] == timestamp:
                return self.key_store[key][m][1]
            elif self.key_store[key][m][0] > timestamp:
                r = m - 1
            else:
                res = self.key_store[key][m][1]
                l = m + 1
        
        return res
        
        
