class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        n = len(nums)
        for i in range(n):
            if nums[i] < 0:
                return i
            else:
                nums[i] = -1 * nums[i]
                
       

        