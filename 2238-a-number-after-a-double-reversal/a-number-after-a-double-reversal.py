class Solution:
    def isSameAfterReversals(self, num: int) -> bool:
        r = int(str(num)[::-1])
        return len(str(num))==len(str(r))