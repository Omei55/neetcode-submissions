class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        n = len(nums)
        dp = set()
        dp.add(0)
        target = sum(nums) // 2

        if sum(nums) % 2:
            return False
        
        for i in range(n-1,-1,-1):
            nextDp = set()

            for j in dp:
                nextDp.add(j + nums[i])
                nextDp.add(j)

            dp = nextDp
        return True if target in dp else False