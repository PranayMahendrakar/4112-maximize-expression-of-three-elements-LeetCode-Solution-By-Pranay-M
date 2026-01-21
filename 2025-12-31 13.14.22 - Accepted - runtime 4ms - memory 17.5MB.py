class Solution:
    def maximizeExpressionOfThree(self, nums: List[int]) -> int:
        # To maximize a + b - c, we want the two largest as a and b, smallest as c
        sorted_nums = sorted(nums)
        # Two largest are at the end, smallest at beginning
        return sorted_nums[-1] + sorted_nums[-2] - sorted_nums[0]