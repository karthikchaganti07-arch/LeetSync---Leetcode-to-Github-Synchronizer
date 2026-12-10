class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {}
        for i in range(len(nums)):
            pos[nums[i]] = i
        m = len(operations)
        for i in range(m):
            if operations[i][0] in pos:
                idx = pos[operations[i][0]]
                nums[idx] = operations[i][1]
                pos[operations[i][1]] = idx
                del pos[operations[i][0]]
        return nums