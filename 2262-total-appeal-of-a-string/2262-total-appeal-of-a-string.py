class Solution(object):
    def appealSum(self, s):
        last_seen = {}
        total_appeal = 0
        current_appeal = 0

        for i, ch in enumerate(s):
            current_appeal += i - last_seen.get(ch, -1)
            last_seen[ch] = i
            total_appeal += current_appeal

        return total_appeal
        