class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res=[]
        nums.sort()
        def recursive(i,temp):
            if i==len(nums):
                res.append(temp.copy())
                return
            temp.append(nums[i])
            recursive(i+1,temp)
            temp.pop()
            while i+1<len(nums) and nums[i]==nums[i+1]:
                i+=1
            recursive(i+1,temp)
        recursive(0,[])
        return res