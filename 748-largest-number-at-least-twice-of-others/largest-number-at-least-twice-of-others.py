class Solution:
    def dominantIndex(self, nums: list[int]) -> int: 
        
        biggest_key = -1
        biggest_value = float("-inf")

        for key,value in enumerate(nums):
            if value > biggest_value:
                biggest_key = key
                biggest_value = value

        for key, value in enumerate(nums):
            if key != biggest_key and biggest_value < value * 2:
                return -1

        return biggest_key
    