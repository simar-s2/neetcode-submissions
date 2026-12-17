class MyCircularQueue:

    def __init__(self, k: int):
        self.queue = [-1 for _ in range(k)]
        self.front = 0
        self.back = 0
        self.n = k

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False
        self.queue[self.back % self.n] = value
        self.back += 1
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False
        self.front += 1
        return True

    def Front(self) -> int:
        return -1 if self.isEmpty() else self.queue[self.front % self.n]
        
    def Rear(self) -> int:
        return -1 if self.isEmpty() else self.queue[(self.back - 1) % self.n]

    def isEmpty(self) -> bool:
        return self.back - self.front == 0
        
    def isFull(self) -> bool:
        return self.back - self.front == self.n
        

# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()