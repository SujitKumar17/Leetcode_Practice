class Solution:
    def secondHighest(self, s: str) -> int:
        digits = sorted({int(c) for c in s if c.isdigit()})
        return digits[-2] if len(digits) >= 2 else -1