class Solution:
    def maxProduct(self, nums):
        n = len(nums)
        r = 0
        for i in range(n):
            for j in range(i + 1, n):
                r = max(r, (nums[i] - 1) * (nums[j] - 1))
        return r