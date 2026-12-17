class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # have a sliding window
        # you have k replacements when you encounter a char that is different
        # once replacements are 0, then we shorten our window
        # until it is valid again taking the max at every iteration
        # continue still end and keep track of the max length
        count = defaultdict(int) 
        max_count = 0

        l = 0
        maxf = 0
        for r in range(len(s)):
            count[s[r]] += 1
            maxf = max(maxf, count[s[r]])
            
            if (r - l + 1) - maxf > k:
                count[s[l]] -= 1
                l += 1
            
            max_count = max(max_count, r - l + 1)

        return max_count


            
