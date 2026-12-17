class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        chr = len(nums)
        exp = chr * (chr + 1) // 2
        return exp - sum(nums)