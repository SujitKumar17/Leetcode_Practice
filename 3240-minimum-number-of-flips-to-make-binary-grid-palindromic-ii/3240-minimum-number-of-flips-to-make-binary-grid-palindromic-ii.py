class Solution(object):
    def minFlips(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        m, n = len(grid), len(grid[0])
        flips = 0
        
        # 1. Process symmetric groups of 4 cells
        for i in range(m // 2):
            for j in range(n // 2):
                ones = (
                    grid[i][j]
                    + grid[m - 1 - i][j]
                    + grid[i][n - 1 - j]
                    + grid[m - 1 - i][n - 1 - j]
                )
                flips += min(ones, 4 - ones)
                
        diff_pairs = 0
        one_pairs = 0
        
        if m % 2 == 1:
            mid_r = m // 2
            for j in range(n // 2):
                if grid[mid_r][j] != grid[mid_r][n - 1 - j]:
                    diff_pairs += 1
                elif grid[mid_r][j] == 1:
                    one_pairs += 1
                    
        if n % 2 == 1:
            mid_c = n // 2
            for i in range(m // 2):
                if grid[i][mid_c] != grid[m - 1 - i][mid_c]:
                    diff_pairs += 1
                elif grid[i][mid_c] == 1:
                    one_pairs += 1
                    
        flips += diff_pairs

        if one_pairs % 2 == 1 and diff_pairs == 0:
            flips += 2
            
        if m % 2 == 1 and n % 2 == 1:
            if grid[m // 2][n // 2] == 1:
                flips += 1
                
        return flips