class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        chronological = sorted(nums)
        for i in range(len(chronological)):
            if chronological[i] != i:
                return i
        return len(nums)