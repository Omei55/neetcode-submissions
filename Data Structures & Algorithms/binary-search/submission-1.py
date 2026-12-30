class Solution:
    def search(self, nums: List[int], target: int) -> int:
        end = len(nums) -1
        start = 0

        while start <= end:
            mid = start + (end-start) //2
            if nums[m]> target:
                end =  mid - 1
            elif nums[m] < target:
                start = mid + 1
            else:
                return mid

        return -1

        

        