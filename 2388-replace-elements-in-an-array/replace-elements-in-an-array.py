class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos={}
        for i in range(len(nums)):
            pos[nums[i]]=i
        for i in range(len(operations)):
            a,b=operations[i]
            idx=pos[a]
            nums[idx]=b
            pos[b]=idx
            del pos[a]
        return nums