class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res=[]
        subarray=[]
        candidates.sort()
        def backtrack(i,currsum):
            if currsum==target:
                res.append(subarray.copy())
                return
            if i>=len(candidates) or currsum>target:
                return
            subarray.append(candidates[i])
            backtrack(i+1,currsum+candidates[i])
            subarray.pop()
            while i+1<len(candidates) and candidates[i+1]==candidates[i]:
                i+=1
            backtrack(i+1,currsum)
        backtrack(0,0)
        a=[]
        for val in res:
            if val not in a:
                a.append(val)
        return a
            