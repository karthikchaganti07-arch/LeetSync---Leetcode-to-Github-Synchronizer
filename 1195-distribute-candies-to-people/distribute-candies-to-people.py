class Solution:
    def distributeCandies(self, candies: int, num_people: int) -> list[int]:
        l=[0]*num_people
        c,i=1,0
        while candies>0:
            l[i%num_people]+=min(candies,c)
            candies-=c
            c+=1
            i+=1
        return l