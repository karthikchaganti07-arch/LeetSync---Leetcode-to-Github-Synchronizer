class Solution:
    def findClosest(self, x: int, y: int, z: int) -> int:
        l=abs(x-z)
        h=abs(y-z)
        return 1 if h>l else 2 if l>h else 0