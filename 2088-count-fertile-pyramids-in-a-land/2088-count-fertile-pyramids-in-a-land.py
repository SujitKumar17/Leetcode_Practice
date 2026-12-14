class Solution(object):
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        def count_upright(g):
            m, n = len(g), len(g[0])
            # Copy grid to store max pyramid height with apex at (r, c)
            dp = [row[:] for row in g]
            total = 0
            
            # Traverse bottom-up from the second-to-last row
            for r in range(m - 2, -1, -1):
                for c in range(1, n - 1):
                    if dp[r][c] == 1 and dp[r + 1][c] > 0:
                        dp[r][c] = 1 + min(dp[r + 1][c - 1], dp[r + 1][c + 1])
                        # A pyramid of height h forms (h - 1) valid pyramids (height >= 2)
                        total += dp[r][c] - 1
            return total

        return count_upright(grid) + count_upright(grid[::-1])
        