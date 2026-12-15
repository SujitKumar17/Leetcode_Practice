class Solution(object):
    def findFarmland(self, land):
        """
        :type land: List[List[int]]
        :rtype: List[List[int]]
        """
        rows, cols = len(land), len(land[0])
        result = []

        for r in range(rows):
            for c in range(cols):
                if land[r][c] == 1:
                    # Find the bottom-most row of this rectangle
                    r2 = r
                    while r2 + 1 < rows and land[r2 + 1][c] == 1:
                        r2 += 1
                    
                    # Find the right-most column of this rectangle
                    c2 = c
                    while c2 + 1 < cols and land[r][c2 + 1] == 1:
                        c2 += 1
                
                    for i in range(r, r2 + 1):
                        for j in range(c, c2 + 1):
                            land[i][j] = 0
                    
                    result.append([r, c, r2, c2])

        return result