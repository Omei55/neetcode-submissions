class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n = len(nums)
        longest = 0
        mySet = set(nums)

        if n == 0:
            return nums

        for num in mySet:
            if num - 1 not in mySet:
                count = 1
                x = num
                while x + 1 in mySet:
                    count += 1
                    x += 1
                    longest = max(count, longest)

        return longest


        