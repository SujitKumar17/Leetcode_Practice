class Solution(object):
    def friendRequests(self, n, restrictions, requests):
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        result = []
        for u, v in requests:
            ru = find(u)
            rv = find(v)
            allowed = True
            if ru != rv:
                for a, b in restrictions:
                    ra = find(a)
                    rb = find(b)
                    if (ra == ru and rb == rv) or (ra == rv and rb == ru):
                        allowed = False
                        break
                if allowed:
                    parent[ru] = rv
            result.append(allowed)
        return result