class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n, total, left = len(nums), sum(nums), 0
        ans, min_diff = 0, float("inf")
        for i, num in enumerate(nums):
            left += num
            right = 0 if i == n - 1 else (total - left) // (n - i - 1)
            diff = abs(left // (i + 1) - right)
            if diff < min_diff:
                min_diff, ans = diff, i
        return ans