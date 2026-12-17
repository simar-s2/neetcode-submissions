class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        hashmap = defaultdict(int)
        max_count = 0
        l = 0
        for r in range(len(s)):
            # if s[r] not in hashmap expand window
            hashmap[s[r]] += 1
            # if the s[r] in hashmap our window is invalid
            while r < len(s) and l < r and hashmap[s[r]] > 1:
                # keep bringing l forward until string valid
                hashmap[s[l]] -= 1
                l += 1
            max_count = max(max_count, r - l + 1)

        return max_count