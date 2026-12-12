class Solution:
    def getSmallestString(self, s: str) -> str:
        c=list(s)
        for i in range(len(c) - 1):
            a,b=c[i],c[i+1]
            if int(a)%2==int(b)%2 and a>b:
                c[i],c[i + 1]=c[i + 1],c[i]
                return "".join(c)
        return s