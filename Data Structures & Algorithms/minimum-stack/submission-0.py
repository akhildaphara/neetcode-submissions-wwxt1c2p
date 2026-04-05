class MinStack:

    def __init__(self):
        self.store = []
        self.low = []
        

    def push(self, val: int) -> None:
        self.store.append(val)
        if len(self.low) == 0:
            self.low.append(val)
        else:
            self.low.append(min(self.low[-1], val))
        

    def pop(self) -> None:
        self.store.pop()
        self.low.pop()
        

    def top(self) -> int:
        return self.store[-1]
        

    def getMin(self) -> int:
        return self.low[-1]
