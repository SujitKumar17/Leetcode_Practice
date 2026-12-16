class Solution(object):
    def shiftGrid(self, grid, k):
        """
        :type grid: List[List[int]]
        :type k: int
        :rtype: List[List[int]]
        """
        m, n = len(grid), len(grid[0])
        total = m * n
        
        # Effective number of shifts
        k %= total
        if k == 0:
            return grid
            
        # Flatten the 2D grid into a 1D list
        flat = [val for row in grid for val in row]
        
        # Shift right by k elements
        shifted = flat[-k:] + flat[:-k]
        
        # Reshape back into an m x n 2D grid
        return [shifted[i * n : (i + 1) * n] for i in range(m)]