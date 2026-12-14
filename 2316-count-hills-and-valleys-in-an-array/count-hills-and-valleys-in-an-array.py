class Solution:
    def countHillValley(self, nums: list[int]) -> int:
        c=0
        l=nums[0]
        for i in range(1, len(nums) - 1):
            if (l<nums[i] and nums[i]>nums[i+1]) or (l>nums[i] and nums[i]<nums[i+1]):
                c+=1
                l=nums[i]
        return c