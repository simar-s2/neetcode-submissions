class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # we need a dp since we can have words that overlap and using anotehr word would result in true output
        # brute force would be to check all combinations
        # better approach would be dp
        # how do we store the word combinations?

        dp = [False] * (len(s) + 1)
        dp[len(s)] = True

        for i in range(len(s) - 1, -1, -1):
            for w in wordDict:
                if (i + len(w)) <= len(s) and s[i: i+ len(w)] == w:
                    dp[i] = dp[i + len(w)]
                if dp[i]:
                    break
        
        return dp[0]
                


                