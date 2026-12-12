class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        max1 = 0
        max2 = 0
        
        for x in nums:
            ax = abs(x)
            if ax > max1:
                max2 = max1
                max1 = ax
            elif ax > max2:
                max2 = ax
                
        return max1 * max2 * 100000