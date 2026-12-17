class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # we will have a set that contains a letter from a - z 
        # if letter in set then we know that the substring is not valid anymore:
        # after that we will make window smaller
        # if letter not in set then we update max substring size and go forward:
        # make window bigger

        chars = set()
        l = 0
        max_len = 0

        for i in range(len(s)):
            if s[i] not in chars:
                chars.add(s[i])
                max_len = max(max_len, i - l + 1)
            else:
                while s[i] in chars:
                    chars.remove(s[l])
                    l += 1
                chars.add(s[i])
        
        return max_len


