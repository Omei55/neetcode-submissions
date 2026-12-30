class Solution:
    def isPalindrome(self, s: str) -> bool:
        n = len(str)
        left = 0
        right = n -1
        def isvaildpalindrom(s, left, right) -> bool:
            if left >= right:
                return True
            if s[left] != s[right]:
                return False
            return isvaildpalindrome(s,left+1, right-1)
        