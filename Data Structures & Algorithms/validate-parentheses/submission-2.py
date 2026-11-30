class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        opening="({["
        for c in s:
            if c in opening:
                stack.append(c)
            elif not stack:
                return False
            elif c==")":
                if stack[-1]=="(":
                    stack.pop()
                else:
                    return False
            elif c=="}":
                if stack[-1]=="{":
                    stack.pop()
                else:
                    return False
            elif c=="]":
                if stack[-1]=="[":
                    stack.pop()
                else:
                    return False
        if len(stack)==0:
            return True
        else:
            return False