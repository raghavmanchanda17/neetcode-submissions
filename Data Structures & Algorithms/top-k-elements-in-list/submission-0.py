class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hmap = defaultdict(int)
        ans=[]
        

        for n in nums:
            hmap[n]=1+hmap.get(n,0)

        
        for i in range(k):
            val_list=list(hmap.values())
            req=max(val_list) 
            key=[i for i in hmap if hmap[i]==req][0]
            ans.append(key)
            hmap[key]=-1 
        return ans
