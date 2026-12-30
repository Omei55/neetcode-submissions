class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        n = len(nums)
        for i in range(n):
            a = nums[i]
            if nums[a] < 0:
                return a
            nums[a] = -nums[a]
           

       

        