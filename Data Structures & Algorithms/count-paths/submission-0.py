class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # n!/ k!(n-k)!
        # there are m -1 + n - 1 total paths we can take
        # choosing the top or down number of paths then rest will be other
        # so choosing n - 1 paths
        # so (n + m - 2) C (n - 1)
        #  (n + m - 2 / (n - 1) *  (m - 1)) * (n + m - 3) / (n - 2)( m - 2)... 
        # 

        if n == 1 and m == 1:
            return 1
        if n < m:
            n, m = m, n
        
        res = j = 1
        for i in range(m, m + n - 1):
            res *= i
            res //= j
            j += 1

        return res
