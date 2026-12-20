class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n=len(nums)
        tmin=0
        tmax=0
        s=[]
        for i in range(n+1):
            while s and (i==n or nums[s[-1]]<nums[i]):
                idx=s.pop()
                l=idx-(s[-1] if s else -1)
                r=i-idx
                tmax+=nums[idx]*l*r
            s.append(i)
        s=[]
        for i in range(n+1):
            while s and (i==n or nums[s[-1]]>nums[i]):
                idx=s.pop()
                l=idx-(s[-1] if s else -1)
                r=i-idx
                tmin+=nums[idx]*l*r
            s.append(i)
        return tmax-tmin