class MedianFinder:
    def __init__(self):
        self.values = []

    def addNum(self, num: int) -> None:
        if len(self.values) == 0:
            self.values.append(num)
        elif num <= self.values[0]:          # smaller than everything → prepend
            self.values.insert(0, num)
        elif num >= self.values[-1]:         # larger than everything → append
            self.values.append(num)
        else:
            for i in range(1, len(self.values)):
                if self.values[i-1] <= num and self.values[i] >= num:
                    self.values.insert(i, num)
                    break

    def findMedian(self) -> float:
        length = len(self.values)
        if length == 1:
            return self.values[0]
        if length % 2 == 1:
            return float(self.values[length // 2])
        else:
            index1 = length // 2                   # fix 4: integer division
            index2 = index1 - 1
            return (self.values[index1] + self.values[index2]) / 2
