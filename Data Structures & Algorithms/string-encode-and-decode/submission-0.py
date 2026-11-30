class Solution:
    def __init__(self):
        self.lenstrs=[]
        self.ans=""
        self.fin=[]
    def encode(self, strs: List[str]) -> str:
        for s in strs:
            self.ans+=s
            self.lenstrs.append(len(s))
        return self.ans
    def decode(self, s: str) -> List[str]:
        start=0
        for i in self.lenstrs:
            temp=""
            for j in range(start,start+i):
                temp+=self.ans[j]
            self.fin.append(temp)
            start+=i
        return self.fin
                  
