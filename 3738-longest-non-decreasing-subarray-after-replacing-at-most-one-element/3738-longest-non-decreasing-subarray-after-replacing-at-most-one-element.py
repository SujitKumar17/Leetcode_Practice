class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 2:
            return n
        
        # pref[i]: length of longest non-decreasing subarray ending at i
        pref = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                pref[i] = pref[i - 1] + 1
                
        # suff[i]: length of longest non-decreasing subarray starting at i
        suff = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suff[i] = suff[i + 1] + 1
                
        # Base case: replacing an element at the start or end of an existing subarray
        ans = max(pref)
        if ans < n:
            ans += 1
            
        # Try replacing nums[i] to connect pref[i - 1] and suff[i + 1]
        for i in range(1, n - 1):
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, pref[i - 1] + 1 + suff[i + 1])
            else:
                ans = max(ans, pref[i - 1] + 1, suff[i + 1] + 1)
                
        return ans
        