class Solution(object):
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        arr = list(hamsters)
        n = len(arr)
        buckets = 0
        
        for i in range(n):
            if arr[i] == 'H':
                # Already fed by a bucket on its left
                if i > 0 and arr[i - 1] == 'B':
                    continue
                if i + 1 < n and arr[i + 1] == '.':
                    arr[i + 1] = 'B'
                    buckets += 1
                # Otherwise, place a bucket to the left
                elif i > 0 and arr[i - 1] == '.':
                    arr[i - 1] = 'B'
                    buckets += 1
                else:
                    return -1           
        return buckets