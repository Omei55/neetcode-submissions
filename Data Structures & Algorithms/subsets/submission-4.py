class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res , sol = [], []

        def backtrack(i):
            if i == n:
                res.append(sol.copy())
                return

            #not pick
            backtrack(i + 1)

            #to pick
            sol.append(num[i])
            backtrack(i+ 1)
            sol.pop
        backtrack(0)
        return res