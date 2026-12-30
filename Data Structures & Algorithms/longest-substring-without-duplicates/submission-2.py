class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        count = 1
        while i < n:

         for i in range(n):
             j = i+1
             if s[j] != s[i]:
                count += 1
             else:
                 j +=1
            
        return count



        