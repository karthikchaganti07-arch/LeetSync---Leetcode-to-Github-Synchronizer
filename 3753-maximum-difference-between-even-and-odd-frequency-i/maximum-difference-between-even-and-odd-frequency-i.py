from collections import Counter
class Solution:
    def maxDifference(self, s: str) -> int:
        c=Counter(s)
        r,m=0,float("inf")
        for i in s:
            if c[i]%2==0:
                m=min(m,c[i])
            else:
                r=max(r,c[i])
        return r-m