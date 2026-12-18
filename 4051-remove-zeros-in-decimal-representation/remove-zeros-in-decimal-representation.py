class Solution:
    def removeZeros(self, n: int) -> int:
        s=str(n)
        r=""
        for i in s:
            if i!="0":
                r+=i
        return int(r)