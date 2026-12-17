class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        freq = defaultdict(int)
        res = []
        n = len(nums)
        
        for num in nums:
            freq[num] += 1

        seen = defaultdict(bool)
        
        for num in nums:
            if num not in seen:
                seen[num] = True
            else:
                continue

            if freq[num] > math.floor((n / 3)):
                res.append(num)
        
        return res