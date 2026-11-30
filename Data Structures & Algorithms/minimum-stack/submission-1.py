class MinStack:

    def __init__(self):
        self.stack=[]
        self.store=[]

    def push(self, val: int) -> None:
        self.store.append(val)
        temp=[]
        while self.stack and val>self.stack[-1]:
            temp.append(self.stack.pop())
        self.stack.append(val)
        self.stack.extend(temp[::-1])

    def pop(self) -> None:
        temp=self.store.pop()
        self.stack.remove(temp)
        return temp

    def top(self) -> int:
        return self.store[-1]

    def getMin(self) -> int:
        return self.stack[-1]
