class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        hset=set(nums)
        for i in range(len(nums)+1):
            if i not in hset:
                return i
