class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l=1
        r=max(piles)
        res=r
        while l<=r:
            mid=(l+r)//2
            t=0
            for i in piles:
                t=t+(i/mid) if i%mid==0 else t+(i//mid)+1
            if t<=h and mid<res:
                res=mid
            elif t>h:
                l=mid+1
            else:
                r=mid-1
        return res