class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        output = 0
        for num in nums:
            if num % 3 == 0: 
                continue
            else:
                output += 1
        return output
                