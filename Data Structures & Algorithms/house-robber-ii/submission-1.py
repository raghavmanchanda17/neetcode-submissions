class Solution:
    def rob(self, nums: List[int]) -> int:
        def helper(nums):
            n=len(nums)
            dp=[0]*n
            dp[0]=nums[0]
            if n==1:
                return dp[0]
            for i in range(1,n):
                dp[i]=max(dp[i-1],dp[i-2]+nums[i])
            return dp[-1]
        if len(nums)==1:
            return nums[0]
        return max(helper(nums[1:]),helper(nums[:-1]))