class Solution:
    def findSubarrays(self, nums: list[int]) -> bool:
        s=set()
        for i in range(len(nums)-1):
            r=nums[i]+nums[i+1]
            if r in s:
                return True
            s.add(r)
        return False