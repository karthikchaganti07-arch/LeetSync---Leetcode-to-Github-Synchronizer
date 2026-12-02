from collections import Counter
class Solution:
    def maxFreqSum(self, s: str) -> int:
        vowels="aeiou"
        c=Counter(s)
        m=r=0
        for i in c:
            if i in vowels:
                m=max(m,c[i])
            else:
                r=max(r,c[i])
        return m+r