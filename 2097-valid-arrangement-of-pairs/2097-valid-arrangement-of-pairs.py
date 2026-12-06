class Solution(object):
    def validArrangement(self, pairs):
        """
        :type pairs: List[List[int]]
        :rtype: List[List[int]]
        """
        graph = defaultdict(list)
        degree = defaultdict(int)  # out - in

        for u, v in pairs:
            graph[u].append(v)
            degree[u] += 1
            degree[v] -= 1
        start = pairs[0][0]
        for node, d in degree.items():
            if d == 1:
                start = node
                break

        # Iterative Hierholzer's algorithm
        stack = [start]
        path = []
        while stack:
            node = stack[-1]
            if graph[node]:
                stack.append(graph[node].pop())
            else:
                path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]