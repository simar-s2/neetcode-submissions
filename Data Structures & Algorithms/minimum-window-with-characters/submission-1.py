class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # if len(t) > len(s) return ""
        # so we can store all of the chars in t into a hashmap
        # then we can start a sliding window
        # if we have no chars from t in s then we keep moving our pointers + 1 
        # once we move our pointers if we find a letter from t in s
        # then we keep growing our window until we find all of them
        count_t, count_s = defaultdict(int), defaultdict(int)
        have, need = 0, 0
        for c in t:
            count_t[c] += 1
            if count_t[c] == 1:
                need += 1
        
        l = 0
        res = ""
        for r in range(len(s)):
            count_s[s[r]] += 1
            if count_t[s[r]] == count_s[s[r]]:
                have += 1

        
            while have == need and l <= r:
                if len(res) == 0 or len(s[l:r + 1]) < len(res):
                    res = s[l:r + 1]
                count_s[s[l]] -= 1
                if count_s[s[l]] < count_t[s[l]]:
                    have -= 1
                l += 1

        return res