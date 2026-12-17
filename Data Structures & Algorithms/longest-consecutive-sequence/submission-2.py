class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # add all nums into hashmap:
        # Input: nums = [2,20,4,10,3,4,5]
        # hashset = {2,20,4,10,5,3}
        # iterate over and find the start of the number
        # if the start of the number exists
        # keep adding to cur and find the longest chain 
        # that particular number makes
        # then max(longest, cur)
        hashset = set(nums)
        longest = 0
        for num in nums:
            if num - 1 not in hashset:
                length = 1
                while num + length in hashset:
                    length += 1
                longest = max(longest, length)
        
        return longest
                


        
