class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        while n != 1:
            tmp = 0
            while n > 0:
                digit = n % 10
                tmp += digit ** 2
                n //= 10
            
            if tmp in seen:
                return False

            seen.add(tmp)
            n = tmp
        
        return True
                

