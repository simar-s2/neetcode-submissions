class Solution:
    def reverse(self, x: int) -> int:
        negative = x < 0

        number = str(x)
        new = []

        for num in number[::-1]:
            if num == '-':
                continue
            new.append(num)

        new = int(''.join(new))

        if negative:
            new *= -1

        if new > 2**31 - 1 or new < -2**31:
            return 0
        else:
            return new