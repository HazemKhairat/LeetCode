class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums = [num * -1 if num < 0 else num for num in nums]
        nums.sort()
        return nums[-1] * nums[-2] * 100000