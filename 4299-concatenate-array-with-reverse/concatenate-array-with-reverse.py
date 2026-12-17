class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        reverse_num = []
        for i in range(len(nums) -1, -1 , -1):
            reverse_num.append(nums[i])
        return nums + reverse_num