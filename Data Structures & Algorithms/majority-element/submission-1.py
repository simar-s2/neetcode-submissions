class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # use defaultdict and add all of the numbers and their frequency in
        freq = defaultdict(int)

        for i in range(len(nums)):
            freq[nums[i]] += 1
            
        return max(freq, key = freq.get)