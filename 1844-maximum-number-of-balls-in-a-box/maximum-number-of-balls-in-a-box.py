from collections import defaultdict
class Solution:
    def countBalls(self, l: int, h: int) -> int:
        res=defaultdict(int)
        for i in range(l,h+1):
            digit=sum(int(d) for d in str(i))
            res[digit]+=1
        return max(res.values())