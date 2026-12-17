class Solution:
    def climbStairs(self, n: int) -> int:
        # we need to find a recursive function for this approach
        # so basically we can have two ways to do this
        # take the number of ways before and add 1 or 2 to it
        # this represents the number of ways we can climb the stairs
        # then finally add the number of ways we can climb both maybe
        
        if n <= 2:
            return n
        
        dp = [0] * (n + 1)
        dp[1], dp[2] = 1, 2

        for i in range(3, n + 1):
            dp[i] = dp[i-1] + dp[i-2]
        
        return dp[n]
