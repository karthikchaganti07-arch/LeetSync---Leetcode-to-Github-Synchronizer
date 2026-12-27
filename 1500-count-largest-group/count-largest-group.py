class Solution:
    def countLargestGroup(self, n: int) -> int:
        count=[0]*37
        for i in range(1,n+1):
            d=sum(int(j) for j in str(i))
            count[d]+=1
        return count.count(max(count))