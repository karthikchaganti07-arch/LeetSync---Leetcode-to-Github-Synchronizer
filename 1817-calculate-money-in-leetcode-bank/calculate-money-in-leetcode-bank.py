class Solution:
    def totalMoney(self, n: int) -> int:
        c=0
        for i in range(n):
            r=i//7
            res=i%7
            c+=1+r+res
        return c