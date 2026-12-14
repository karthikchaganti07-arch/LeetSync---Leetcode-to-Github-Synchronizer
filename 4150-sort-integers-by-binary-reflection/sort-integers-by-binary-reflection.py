class Solution:
    def sortByReflection(self, nums: List[int]) -> List[int]:
        def key(x):
            b=bin(x)[2:]
            r=b[::-1]
            return (int(r,2),x)
        return sorted(nums,key=key)