class Solution(object):
    def nthUglyNumber(self, n):
        """
        :type n: int
        :rtype: int
        """
        ugly = [1] * n
        i2 = i3 = i5 = 0

        for idx in range(1, n):
            next_2 = ugly[i2] * 2
            next_3 = ugly[i3] * 3
            next_5 = ugly[i5] * 5

            next_ugly = min(next_2, next_3, next_5)
            ugly[idx] = next_ugly

            # Advance all matching pointers so duplicate values are skipped
            if next_ugly == next_2:
                i2 += 1
            if next_ugly == next_3:
                i3 += 1
            if next_ugly == next_5:
                i5 += 1

        return ugly[-1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.nthUglyNumber(1) == 1
    assert sol.nthUglyNumber(10) == 12
    assert sol.nthUglyNumber(15) == 24
    assert sol.nthUglyNumber(1690) == 2123366400
    print("All tests passed!")
        