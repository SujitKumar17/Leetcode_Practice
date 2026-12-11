class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        n, m = len(s), len(t)
    
        if n > m:
            return False
        pref = [m] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                pref[i] = j
                j += 1
            else:
                break

        if pref[n - 1] < m:
            return True
        suff = [-1] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                suff[i] = j
                j -= 1
            else:
                break
        for i in range(n):

            left_bound = pref[i - 1] if i > 0 else -1
            # Latest index in t before matching s[i+1...n-1]
            right_bound = suff[i + 1] if i + 1 < n else m
            
            if left_bound < m and right_bound > -1 and left_bound + 1 < right_bound:
                return True
                
        return False