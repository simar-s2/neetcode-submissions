class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2): return False
        freq = defaultdict(int)

        for i in range(len(s1)):
            freq[s1[i]] += 1
        
        l = 0
        cur = defaultdict(int)
        for r in range(len(s2)):
            if r - l == len(s1):
                cur[s2[l]] -= 1
                if cur[s2[l]] == 0:
                    del cur[s2[l]]
                l += 1
            cur[s2[r]] += 1
            if cur == freq:
                return True
            

        return False