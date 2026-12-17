class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        tmp = [0] * len(s)
        for i in range(len(s)):
            print(len(s)-i-1)
            tmp[len(s)-i-1] = s[i]
        for i in range(len(s)):
            s[i] = tmp[i]



        