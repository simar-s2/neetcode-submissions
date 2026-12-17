class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # Lets try dfs approach
        memo = {}
        def dfs(string):
            if string in memo:
                return memo[string]
            if len(string) == 0:
                return True


            for i in range(1, len(string) + 1):
                if string[0:i] in wordDict:
                    if dfs(string[i:]):
                        memo[string] = True
                        return True

            memo[string] = False
            return False
        
        return dfs(s)
            
