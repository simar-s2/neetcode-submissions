class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        cur = []

        def dfs(cur):
            if len(cur) == len(nums):
                res.append(cur[:])
                cur = []
                return
            
            for num in nums:
                if num in cur:
                    continue
                cur.append(num)
                dfs(cur)
                cur.remove(num)

        
        dfs(cur)
        return res


