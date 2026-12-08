class Solution:
    def twoSum(self, nums, target):
        seen = {}
        for i in range(len(nums)):
            n = nums[i]
            addend = target - n
            if addend in seen:
                return [seen[addend], i]
            seen[n] = i