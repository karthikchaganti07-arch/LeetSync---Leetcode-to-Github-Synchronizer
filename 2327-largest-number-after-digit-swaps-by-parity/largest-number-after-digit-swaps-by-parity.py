class Solution:
    def largestInteger(self, num: int) -> int:
        s=sorted(str(num),reverse=True)
        l,r=[],[]
        for i in s:
            if int(i)%2==0:
                l.append(i)
            else:
                r.append(i)
        res=[]
        a=b=0
        for i in str(num):
            if int(i)%2==0:
                res.append(l[a])
                a+=1
            else:
                res.append(r[b])
                b+=1
        return int("".join(res))