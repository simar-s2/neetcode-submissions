class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        dp = {s[0]: True}
        l, r = 0, 1
        longest_len = 1
        
        while r < len(s):
            if s[r] not in dp:
                dp[s[r]] = True
                length = r - l + 1
                longest_len = max(length, longest_len)
                r += 1
            else:
                dp.pop(s[l])
                l += 1
        return longest_len