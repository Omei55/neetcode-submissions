
class Solution:
    def longestPalindrome(self, s: str) -> str:
        def matchExpan(l, r, s):
            n = len(s)
            resInd = (0, 0)
            W = 0

            while l >= 0 and r < n and s[l] == s[r]:
                resInd = (l, r)
                W = r - l + 1
                l, r = l - 1, r + 1

            return resInd, W

        n = len(s)
        if n == 0:
            return ''

        longestlen = 0
        longestInd = (0, 0)

        for i in range(n):
            bestInd, w = matchExpan(i, i, s)
            if w > longestlen:
                longestInd, longestlen = bestInd, w

            bestInd, w = matchExpan(i, i + 1, s)
            if w > longestlen:
                longestInd, longestlen = bestInd, w

        start, end = longestInd
        return s[start:end + 1]
