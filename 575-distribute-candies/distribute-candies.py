class Solution:
    def distributeCandies(self, candyType: list[int]) -> int:
        s=set(candyType)
        n=len(candyType)//2
        return min(len(s),n)