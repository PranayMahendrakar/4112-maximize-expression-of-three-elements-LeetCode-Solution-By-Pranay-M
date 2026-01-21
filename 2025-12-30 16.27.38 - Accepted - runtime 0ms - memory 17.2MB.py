class Solution:
    def maximizeExpressionOfThree(self, nums: List[int]) -> int:
        nums_sorted = sorted(nums)
        # Take two largest and one smallest
        return nums_sorted[-1] + nums_sorted[-2] - nums_sorted[0]