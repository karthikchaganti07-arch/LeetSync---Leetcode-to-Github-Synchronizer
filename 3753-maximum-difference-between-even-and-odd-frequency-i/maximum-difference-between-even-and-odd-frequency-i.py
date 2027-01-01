from collections import Counter
class Solution:
    def maxDifference(self, s: str) -> int:
        c=Counter(s)
        m=[v for v in c.values() if v%2==1]
        r=[v for v in c.values() if v%2==0]
        return max(m)-min(r)