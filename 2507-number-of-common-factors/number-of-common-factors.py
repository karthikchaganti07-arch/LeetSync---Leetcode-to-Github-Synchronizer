class Solution:
    def commonFactors(self, a: int, b: int) -> int:
        r=[]
        for i in range(1,a+1):
            if a%i==0:
                r.append(i)
        c=0
        for i in range(1,b+1):
            if b%i==0 and i in r:
                c+=1
        return c