from collections import deque


class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        group = group[:]
        gid = m
        for i in range(n):
            if group[i] == -1:
                group[i] = gid
                gid += 1
        total_groups = gid

        item_graph = [[] for _ in range(n)]
        item_indeg = [0] * n
        group_graph = [[] for _ in range(total_groups)]
        group_indeg = [0] * total_groups

        for i in range(n):
            for b in beforeItems[i]:
                if group[b] == group[i]:
                    # same-group edge: only matters inside the group
                    item_graph[b].append(i)
                    item_indeg[i] += 1
                else:
                    group_graph[group[b]].append(group[i])
                    group_indeg[group[i]] += 1

        def topo_sort(nodes, graph, indeg):
            queue = deque([v for v in nodes if indeg[v] == 0])
            order = []
            while queue:
                v = queue.popleft()
                order.append(v)
                for nxt in graph[v]:
                    indeg[nxt] -= 1
                    if indeg[nxt] == 0:
                        queue.append(nxt)
            if len(order) == len(nodes):
                return order
            return []

        group_order = topo_sort(list(range(total_groups)), group_graph, group_indeg)
        if not group_order:
            return []

        members = [[] for _ in range(total_groups)]
        for i in range(n):
            members[group[i]].append(i)

        result = []
        for g in group_order:
            nodes = members[g]
            if not nodes:
                continue
            order = topo_sort(nodes, item_graph, item_indeg)
            if not order:
                return []
            result.extend(order)

        return result