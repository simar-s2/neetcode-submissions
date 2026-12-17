class Solution:
    def countBits(self, n: int) -> List[int]:
        res = []

        for i in range(n + 1):
            j = i
            count = 0
            while j:
                count += j & 1
                j >>= 1
            res.append(count)
        
        return res
                