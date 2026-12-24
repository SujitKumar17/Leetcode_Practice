class Solution:
    def smallestPalindrome(self, s: str) -> str:
        n = len(s)
        half = sorted(s[:n//2])
        mid = s[n//2] if n % 2 == 1 else ""
        left = "".join(half)
        return left + mid + left[::-1]