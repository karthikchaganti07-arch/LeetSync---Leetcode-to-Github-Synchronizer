class Solution:
    def rearrangeString(self, s: str, x: str, y: str) -> str:
        r=y*s.count(y)
        res="".join(c for c in s if c!=y)
        return r+res