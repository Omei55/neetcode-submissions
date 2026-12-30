class Solution:
    def helper(self, nums):
        house0 = 0
        house1 = 0
        for num in nums:
            currH = max(num +house0 , house1)
            house0 = house1
            house1 = currH
        return currH
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        return self.helper(nums)
        