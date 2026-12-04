class Solution(object):
    def sumAndMultiply(self, s, queries):
        """
        :type s: str
        :type queries: List[List[int]]
        :rtype: List[int]
        """
        MOD = 10**9 + 7
        n = len(s)

        cnt = [0] * (n + 1)    # number of non-zero digits in s[:i]
        total = [0] * (n + 1)  # sum of digits in s[:i]
        H = [0] * (n + 1)      # concatenation of non-zero digits in s[:i], mod p
        pw = [1] * (n + 1)     # powers of 10, mod p

        for i in range(n):
            d = int(s[i])
            pw[i + 1] = pw[i] * 10 % MOD
            cnt[i + 1] = cnt[i]
            total[i + 1] = total[i] + d
            H[i + 1] = H[i]
            if d != 0:
                cnt[i + 1] += 1
                H[i + 1] = (H[i] * 10 + d) % MOD

        ans = []
        for l, r in queries:
            k = cnt[r + 1] - cnt[l]                 # non-zero digits in range
            x = (H[r + 1] - H[l] * pw[k]) % MOD     # concatenated value mod p
            digit_sum = total[r + 1] - total[l]
            ans.append(x * digit_sum % MOD)
        return ans
        