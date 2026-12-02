class Solution(object):
    def maxSum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        MOD = 10 ** 9 + 7

        # count[b] = how many numbers have bit b set (values up to 1e9 < 2^30)
        count = [0] * 30
        for x in nums:
            for b in range(30):
                if (x >> b) & 1:
                    count[b] += 1

        ans = 0
        for _ in range(k):
            cur = 0
            for b in range(30):
                if count[b] > 0:
                    cur |= (1 << b)
                    count[b] -= 1
            ans = (ans + cur * cur) % MOD
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxSum([2, 6, 5, 8], 2) == 261
    assert sol.maxSum([4, 5, 4, 7], 3) == 90
    assert sol.maxSum([1], 1) == 1
    assert sol.maxSum([1, 1, 1], 3) == 3
    assert sol.maxSum([1, 2, 4], 1) == 49
    print("All tests passed!")