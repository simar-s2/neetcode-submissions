class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        res = r

        while l <= r:
            k = (l + r) // 2
            
            total_hours = 0
            for i in range(len(piles)):
                total_hours += math.ceil(piles[i]/k)
            
            print(total_hours)
            print(k)
        
            if total_hours <= h:
                r = k - 1
                res = k
            else:
                l = k + 1

                

        return res