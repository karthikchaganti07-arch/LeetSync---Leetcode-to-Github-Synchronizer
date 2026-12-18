class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        c=0
        s=str(n)
        r=set(s)
        for i in r:
            c+=s.count(i)*int(i)
        return c