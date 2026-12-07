class Solution:
    def isTrionic(self, nums: List[int]) -> bool:
        l=[]
        for i in range(len(nums)-1):
            if nums[i]>nums[i+1]:
                step="down"
            elif nums[i]<nums[i+1]:
                step="up"
            else:
                return False
            if not l or l[-1]!=step:
                l.append(step)
        return l==["up","down","up"]