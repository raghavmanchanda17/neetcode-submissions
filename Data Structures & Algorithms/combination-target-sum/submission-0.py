class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res=[]
        subarray=[]
        def backtrack(i,currsum):
            if currsum==target:
                res.append(subarray.copy())
                return
            if i>=len(nums) or currsum>target:
                return
            subarray.append(nums[i])
            backtrack(i,currsum+nums[i])
            subarray.pop()
            backtrack(i+1,currsum)
        backtrack(0,0)
        return res