class Solution:
    def splitNum(self, num: int) -> int:
        r,s="",""
        res=sorted(str(num))
        for i in range(len(res)):
            if i%2==0:
                r+=res[i]
            else:
                s+=res[i]
        return int(r)+int(s)