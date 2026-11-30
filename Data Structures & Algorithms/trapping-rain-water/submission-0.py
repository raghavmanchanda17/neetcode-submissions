class Solution:
    def trap(self, height: List[int]) -> int:
        l,r=0,len(height)-1
        maxl=[0]*len(height)
        maxr=[0]*len(height)
        minh=[0]*len(height)
        for i in range(1,len(height)):
            maxl[i]=max(height[i-1],maxl[i-1])
        for j in range(len(height)-2,-1,-1):
            maxr[j]=max(height[j+1],maxr[j+1])
        for k in range(len(height)):
            minh[k]=min(maxl[k],maxr[k])
        res=0
        for i in range(len(height)):
            res+=max(0,minh[i]-height[i])
        return res        