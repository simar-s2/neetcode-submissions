class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # have a sliding window
        # you have k replacements when you encounter a char that is different
        # once replacements are 0, then we shorten our window
        # until it is valid again taking the max at every iteration
        # continue still end and keep track of the max length
        count = defaultdict(int)
        res = 0
        l = 0

        for r in range(len(s)):
            count[s[r]] += 1

            while (r - l + 1) - max(count.values()) > k:
                count[s[l]] -= 1
                l += 1
            
            res = max(res, r - l + 1)

        return res
            
