class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # n = 2 => ["()()", "(())"]
        res = []
        
        def backtrack(current_string, open, close):
            if open == n and close == n:
                res.append(current_string)
                return
            
            if open < n:
                backtrack(current_string + "(", open + 1, close)
            
            if close < open:
                backtrack(current_string + ")", open, close + 1)

        backtrack ("", 0, 0)

        return res
            



        