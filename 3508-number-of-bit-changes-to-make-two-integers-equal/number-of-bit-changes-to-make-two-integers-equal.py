class Solution:
    def minChanges(self, n: int, k: int) -> int:
        if n==k:
            return 0
        if k>n:
            return -1
        m=max(n.bit_length(),k.bit_length())
        b=bin(n)[2:].zfill(m)
        r=bin(k)[2:].zfill(m)
        count=0
        for i in range(m):
            if b[i]=='0' and r[i]=='1':
                return -1
            if b[i]=='1' and r[i]=='0':
                count+=1
        return count