class Solution:
    def countPartitions(self, nums: List[int]) -> int:
        c=0
        for i in range(len(nums)-1):
            s=sum(nums[:i])-sum(nums[i:])
            if s%2==0:
                c+=1
        return c