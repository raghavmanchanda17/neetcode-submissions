class Solution:
    def isValid(self, s: str) -> bool:
        stack=[0]
        for i in s:
            if i != ")" and i != "]" and i != "}":
                stack.append(i)
            elif i == ")": 
                if stack[len(stack)-1] == "(":
                    stack.pop()
                else: 
                    return False
            elif i == "]": 
                if stack[len(stack)-1] == "[":
                    stack.pop()
                else: 
                    return False
            elif i == "}": 
                if stack[len(stack)-1] == "{":
                    stack.pop()
                else: 
                    return False
        if len(stack)>1:
            return False
        return True
