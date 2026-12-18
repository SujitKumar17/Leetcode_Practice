class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        
        # Build prefix sums for nums and cost
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]
        
        total_cost = pref_cost[n]
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        
        for j in range(1, n + 1):
            p_j = pref_nums[j]
            c_j = pref_cost[j]
            base = p_j * c_j + k * total_cost
            slope = p_j + k
            
            best = float('inf')
            for i in range(j):
                val = dp[i] - slope * pref_cost[i]
                if val < best:
                    best = val
            dp[j] = base + best
            
        return dp[n]