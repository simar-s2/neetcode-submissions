class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # have a sliding window
        # you have k replacements when you encounter a char that is different
        # once replacements are 0, then we shorten our window
        # until it is valid again taking the max at every iteration
        # continue still end and keep track of the max length
        char_count = defaultdict(int)
        max_length = 0
        left = 0
        for right in range(len(s)):
            # add the new character to the window
            char_count[s[right]] += 1
            # shrink while the window needs more than k changes, using the true top count
            while (right - left + 1) - max(char_count.values()) > k:
                char_count[s[left]] -= 1
                left += 1
            # window is truly valid here, so record its size
            max_length = max(max_length, right - left + 1)
        return max_length

        
            
