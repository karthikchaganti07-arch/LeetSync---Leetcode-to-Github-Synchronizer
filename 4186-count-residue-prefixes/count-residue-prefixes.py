class Solution:
    def residuePrefixes(self, s: str) -> int:
        r=set()
        c=0
        for i in range(len(s)):
            r.add(s[i])
            if len(r)==(i+1)%3:
                c+=1
        return c