class Solution:
    def isFascinating(self, n: int) -> bool:
        s=str(n)+str(n*2)+str(n*3)
        print(s)
        for i in range(1,10):
            if s.count(str(i))!=1:
                return False
        return True