class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n = len(nums)
        count = 1
        Myset = {}
        
        if len(nums) == 1:
            return nums

        for i in range(n):
            if nums[i]-1 in MySet:
                count += 1
            
            Myset.add(nums[i])
        return count


        