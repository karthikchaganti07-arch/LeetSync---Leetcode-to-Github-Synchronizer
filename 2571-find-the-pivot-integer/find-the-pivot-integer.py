class Solution:
    def pivotInteger(self, n: int) -> int:
        res=[i for i in range(1,n+1)]
        for i in range(len(res)):
            if sum(res[:i+1])==sum(res[i:]):
                return res[i]
        return -1