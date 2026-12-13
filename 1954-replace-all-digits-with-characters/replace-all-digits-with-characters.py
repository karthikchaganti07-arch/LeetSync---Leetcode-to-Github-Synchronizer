class Solution:
    def replaceDigits(self, s: str) -> str:
        r=""
        for i in range(len(s)):
            if s[i].isalpha():
                r+=s[i]
            elif s[i].isdigit():
                r += chr(ord(s[i-1]) + int(s[i]))
        return r