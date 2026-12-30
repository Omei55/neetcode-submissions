class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for char in strs:
            res += str(len(strs)) + "#" + char

        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(char):
            j = i 
            while str[j] != "#":
                j += 1
            length = int(str[i:j])
            res.append(str[j + 1: j+1+lenght])
            i = j+1+length
        return result

