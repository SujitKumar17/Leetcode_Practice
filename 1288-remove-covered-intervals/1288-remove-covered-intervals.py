class Solution(object):
    def removeCoveredIntervals(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: int
        """
        intervals = sorted(intervals, key=lambda x: (x[0], -x[1]))
        count = 0
        max_end = 0
        for start, end in intervals:
            if end > max_end:
                count += 1
                max_end = end
        return count


if __name__ == "__main__":
    sol = Solution()
    assert sol.removeCoveredIntervals([[1, 4], [3, 6], [2, 8]]) == 2
    assert sol.removeCoveredIntervals([[1, 4], [2, 3]]) == 1
    assert sol.removeCoveredIntervals([[1, 2]]) == 1
    assert sol.removeCoveredIntervals([[1, 4], [1, 5]]) == 1
    assert sol.removeCoveredIntervals([[1, 2], [3, 4], [5, 6]]) == 3
    assert sol.removeCoveredIntervals([[0, 10], [1, 2], [3, 4], [5, 6]]) == 1
    print("All tests passed!")