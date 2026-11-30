from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts=Counter(nums)
        counts=sorted(((j,i) for i,j in counts.items()),reverse=True)
        res=[]
        for i in range(k):
            _,j=counts[i]
            res.append(j)
        return res