class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        i = 0
        j = i+1
        n = len(nums)
        for i in range(0,n+1):
            if nums[i] + nums[j] == target:
                return i, j
            else:
                j += 1

        return i,j





        