class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 3:
            return n

        # L[i] = length of longest arithmetic subarray ending at i
        L = [1] * n
        L[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                L[i] = L[i - 1] + 1
            else:
                L[i] = 2

        # R[i] = length of longest arithmetic subarray starting at i
        R = [1] * n
        R[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                R[i] = R[i + 1] + 1
            else:
                R[i] = 2

        ans = max(L)

        # Case 1: Extend an existing arithmetic subarray by changing one adjacent element
        for i in range(n):
            if i + 1 < n:
                ans = max(ans, L[i] + 1)
            if i - 1 >= 0:
                ans = max(ans, R[i] + 1)

        # Case 2: Bridge the left and right sides by replacing nums[i]
        for i in range(1, n - 1):
            diff = nums[i + 1] - nums[i - 1]
            if diff % 2 == 0:
                d = diff // 2
                left_len = L[i - 1] if (i >= 2 and nums[i - 1] - nums[i - 2] == d) else 1
                right_len = R[i + 1] if (i + 2 < n and nums[i + 2] - nums[i + 1] == d) else 1
                ans = max(ans, left_len + 1 + right_len)

        return ans