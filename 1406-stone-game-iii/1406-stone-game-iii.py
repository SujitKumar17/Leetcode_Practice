class Solution:
    def stoneGameIII(self, stoneValue: list[int]) -> str:
        n = len(stoneValue)
        dp = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            dp[i] = max(sum(stoneValue[i:i+k]) - dp[i+k] for k in range(1, 4) if i + k <= n)
        return "Alice" if dp[0] > 0 else "Bob" if dp[0] < 0 else "Tie"
