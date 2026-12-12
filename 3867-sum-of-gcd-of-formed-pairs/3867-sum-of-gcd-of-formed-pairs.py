class Solution(object):
    def gcdSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        def get_gcd(a, b):
            while b:
                a, b = b, a % b
            return a

        prefix_gcd = []
        mx = 0
        for num in nums:
            if num > mx:
                mx = num
            prefix_gcd.append(get_gcd(num, mx))

        prefix_gcd.sort()

        left, right = 0, len(prefix_gcd) - 1
        total_sum = 0

        while left < right:
            total_sum += get_gcd(prefix_gcd[left], prefix_gcd[right])
            left += 1
            right -= 1

        return total_sum