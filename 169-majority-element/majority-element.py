class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        number, count = None, 0

        for num in nums:
            if count == 0:
                number = num
            count += 1 if num==number else -1 
        return number
            