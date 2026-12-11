class Solution:
    def maxWidthOfVerticalArea(self, points: list[list[int]]) -> int:
        points.sort()
        m=float("-inf")
        for i in range(1,len(points)):
            w=points[i][0]-points[i-1][0]
            if w>m:
                m=w
        return m