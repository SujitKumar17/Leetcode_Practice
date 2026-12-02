class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        res = []
        n1, n2 = len(word1), len(word2)
        i = 0
        while i < n1 and i < n2:
            res.append(word1[i])
            res.append(word2[i])
            i += 1
        res.append(word1[i:])
        res.append(word2[i:])
        return ''.join(res)


if __name__ == "__main__":
    sol = Solution()
    assert sol.mergeAlternately("abc", "pqr") == "apbqcr"
    assert sol.mergeAlternately("ab", "pqrs") == "apbqrs"
    assert sol.mergeAlternately("abcd", "pq") == "apbqcd"
    assert sol.mergeAlternately("a", "b") == "ab"
    assert sol.mergeAlternately("a", "bcdef") == "abcdef"
    assert sol.mergeAlternately("abcdef", "z") == "azbcdef"
    print("All tests passed!")