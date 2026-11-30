class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        for s in tokens:
            if s == "+":
                m=int(stack.pop())
                n=int(stack.pop())
                stack.append(n+m) 
            elif s == "*":
                m=int(stack.pop())
                n=int(stack.pop())
                stack.append(n*m) 
            elif s == "-":
                m=int(stack.pop())
                n=int(stack.pop())
                stack.append(n-m)  
            elif s == "/":
                m=int(stack.pop())
                n=int(stack.pop())
                stack.append(n/m)
            else:
                stack.append(s)
                print(stack)
        return int(stack.pop())      