from collections import Counter
class Solution:
    def duplicateNumbersXOR(self, nums: List[int]) -> int:
        c=Counter(nums)
        r=0
        for num in c:
            if c[num]==2:
                r^=num
        return r