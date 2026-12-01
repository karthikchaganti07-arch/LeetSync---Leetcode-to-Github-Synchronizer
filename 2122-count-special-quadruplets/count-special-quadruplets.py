from collections import Counter
class Solution:
    def countQuadruplets(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0
        count = Counter()
        for b in range(n - 1, 0, -1):
            for a in range(b - 1, -1, -1):
                ans += count[nums[a] + nums[b]]
            for d in range(n - 1, b, -1):
                count[nums[d] - nums[b]] += 1
        return ans