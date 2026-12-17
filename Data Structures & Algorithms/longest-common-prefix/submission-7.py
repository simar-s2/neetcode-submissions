class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        long_pre = ""

        for j in range(len(strs[0])):
            count = 1
            for i in range(1, len(strs)):
                if j >= len(strs[i]) or strs[i - 1][j] != strs[i][j]:
                    break
                count += 1
            if count == len(strs):
                long_pre += strs[0][j]
            else:
                break

        return long_pre
                    
                
                