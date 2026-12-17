class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        hashmap = {}

        for num in nums:
            if num not in hashmap:
                hashmap[num] = True
        
        for num in nums:
            if num in hashmap:
                cur_len = 0
                while num in hashmap:
                    cur_len += 1
                    num += 1
                longest = max(cur_len, longest)
        
        return longest
                
