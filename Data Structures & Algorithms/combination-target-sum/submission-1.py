class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def dfs(i, curr , total):
            if total == target:
                res.append(curr[:])
                return
            if i > len(candidates) or total > target:
                return
            
            curr.append(candidate[i])
            dfs(i, cur, total + candidate[i])
            cur.pop()
            dfs(i + 1, cur, total )

        dfs(0,[], 0)
        return res

    

        