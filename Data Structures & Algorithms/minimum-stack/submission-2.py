class MinStack:

    def __init__(self):
        self.stack=[]
        self.store=[]

    def push(self, val: int) -> None:
        self.store.append(val)
        val=min(val,self.stack[-1] if self.stack else val)
        self.stack.append(val)

    def pop(self) -> None:
        self.stack.pop()
        self.store.pop()

    def top(self) -> int:
        return self.store[-1]

    def getMin(self) -> int:
        return self.stack[-1]
