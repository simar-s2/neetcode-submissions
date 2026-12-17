class Solution:
    def partition(self, s: str) -> List[List[str]]:
        # check if we reached the len of string
        # if we did add whatever current string we have to result
        # else have a loop checking if substrings are palindromes
        # keep the partition growing with a loop and dfs further whenever we find a palindrome
        
        res = []
        cur = []

        def dfs(i):
            if i == len(s):
                res.append(cur[:])
                return
            
            for j in range(i + 1, len(s) + 1):
                if s[i:j] == s[i:j][::-1]:
                    cur.append(s[i:j])
                    dfs(j)
                    cur.pop()

        dfs(0)
        return res



        