from functools import cache
class Solution:
    def rob(self, nums: List[int]) -> int:
        i1 = self.helper(nums[:-1])
        i2 = self.helper(nums[1:])
        return max(i1, i2, nums[0])

    def helper(self, array):
        rob1, rob2 = 0, 0
        for i in array:
            newRob = max(rob1 + i, rob2)
            rob1 = rob2
            rob2 = newRob
        return max(rob1, rob2)

            
