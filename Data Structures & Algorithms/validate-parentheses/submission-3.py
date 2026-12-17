class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for b in s:
            # 1. If it's an opening bracket, push to stack
            if b == '(' or b == '{' or b == '[':
                stack.append(b)
            
            else:
                # 2. If it's a closing bracket, but the stack is empty, 
                # it's invalid (e.g., s = "]")
                if not stack:
                    return False
                
                # 3. Check if the closing bracket matches the top of the stack
                if b == ')' and stack[-1] == '(':
                    stack.pop()
                elif b == '}' and stack[-1] == '{':
                    stack.pop()
                elif b == ']' and stack[-1] == '[':
                    stack.pop()
                else:
                    # 4. If it's a closing bracket but doesn't match the top, 
                    # it's invalid (e.g., s = "([)]")
                    return False
            
        # 5. If the stack is empty, all brackets were matched correctly
        return not stack