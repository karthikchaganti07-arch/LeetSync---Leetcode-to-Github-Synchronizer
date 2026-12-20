class Solution:
    def countPartitions(self, nums: List[int]) -> int:
        c=0
        s,r=sum(nums),0
        for i in nums[:-1]:
            s-=i
            r+=i
            if (s-r)%2==0:
                c+=1
        return c