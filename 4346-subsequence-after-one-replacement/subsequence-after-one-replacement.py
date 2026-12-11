class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n,m=len(s),len(t)
        if n>m:
            return False
        a,b=0,0
        for ch in t:
            if b<n and ch==s[b]:
                b+=1
            if a+1>b:
                b=a+1
            if a<n and ch==s[a]:
                a+=1
        return b>=n