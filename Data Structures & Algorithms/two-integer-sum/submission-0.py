class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        smap={}
        for i,n in enumerate(nums):
            diff = target-n
            if diff in smap:
                return[smap[diff],i]
            smap[n]=i