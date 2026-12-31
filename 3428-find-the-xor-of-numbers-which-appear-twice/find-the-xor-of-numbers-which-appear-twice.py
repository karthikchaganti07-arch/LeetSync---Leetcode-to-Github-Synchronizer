from collections import Counter
class Solution:
    def duplicateNumbersXOR(self, nums: List[int]) -> int:
        c=Counter(nums)
        r=0
        for num,count in c.items():
            if count==2:
                r^=num
        return r