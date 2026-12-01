class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        def lcm(x, y):
            p = x * y
            while y:
                x, y = y, x % y
            return p // x

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        left, right = 1, 2 * 10**9
        while left < right:
            mid = (left + right) // 2
            count = (mid // a + mid // b + mid // c
                     - mid // ab - mid // bc - mid // ac
                     + mid // abc)
            if count >= n:
                right = mid
            else:
                left = mid + 1

        return int(left)