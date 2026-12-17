class Solution:
    def reverse(self, x: int) -> int:
        negative = False
        if x < 0:
            negative = True

        number = str(x)
        new = ''

        for num in number[::-1]:
            if num == '-':
                continue
            new += num
        
        new = int(new)
        
        if negative:
            new *= -1

        if new > 2**31 - 1 or new < -2**31:
            return 0
        else:
            return new

            