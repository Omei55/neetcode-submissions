class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        mySet = {}
        for i in nums:
            if n in mySet:
                return False
            mySet[i] = 1

        return false
        