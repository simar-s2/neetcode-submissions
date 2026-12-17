class Solution:
    def countSubstrings(self, s: str) -> int:
        # so we do one pass over the string
        # each pass we expand the left and right pointers from i 
        # in odd cases l, r = i, i
        # in even cases l, r = i, i + 1
        # we get one new substring for when even and when odd 
        # keep global var and add to count when substring found

        res_len = 0
        n = len(s)

        for i in range(n):
            l, r = i, i
            while l >= 0 and r <= n-1 and s[l] == s[r]:
                res_len += 1
                l -= 1
                r += 1
            
            l, r = i, i + 1
            while l >= 0 and r <= n-1 and s[l] == s[r]:
                res_len += 1
                l -= 1
                r += 1

        return res_len
