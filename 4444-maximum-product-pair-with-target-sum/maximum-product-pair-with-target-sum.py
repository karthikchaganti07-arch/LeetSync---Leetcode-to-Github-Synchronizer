class Solution:
    def maxProductPair(self, nums: list[int], target: int) -> list[int]:
        m = float("-inf")
        l = [-1,-1]
        for i in range(len(nums)):
            t=target-nums[i]
            if t!=nums[i] and t in nums[i+1:]:
                if nums[i]*t>m:
                    m=nums[i]*t
                    j=nums.index(t,i+1)
                    l=[i,j] if nums[i]>t else [j,i]
        return l