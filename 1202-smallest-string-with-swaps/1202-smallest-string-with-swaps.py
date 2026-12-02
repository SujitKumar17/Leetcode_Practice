from collections import defaultdict


class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            root = x
            while parent[root] != root:
                root = parent[root]
            while parent[x] != root:
                nxt = parent[x]
                parent[x] = root
                x = nxt
            return root

        def union(a, b):
            ra = find(a)
            rb = find(b)
            if ra == rb:
                return
            if rank[ra] < rank[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            if rank[ra] == rank[rb]:
                rank[ra] += 1

        for a, b in pairs:
            union(a, b)

        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)

        res = [''] * n
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)
            for idx, ch in zip(indices, chars):
                res[idx] = ch

        return ''.join(res)


if __name__ == "__main__":
    sol = Solution()
    assert sol.smallestStringWithSwaps("dcab", [[0, 3], [1, 2]]) == "bacd"
    assert sol.smallestStringWithSwaps("dcab", [[0, 3], [1, 2], [0, 2]]) == "abcd"
    assert sol.smallestStringWithSwaps("cba", [[0, 1], [1, 2]]) == "abc"
    assert sol.smallestStringWithSwaps("a", []) == "a"
    assert sol.smallestStringWithSwaps("zyx", []) == "zyx"
    print("All tests passed!")