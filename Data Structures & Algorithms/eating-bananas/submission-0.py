class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left , right = 0 , max(piles)
        res = right

        while left < right:
            hours = 0
            k = (left + right ) // 2
            for p in piles:
                hours += math.ceil(p/k)
            if hours <= k:
                res = min(res, k)
                right = k - 1
            else:
                left = k + 1
            
        return res
        