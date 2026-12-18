class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)

        # P[i]: sum of nums[0..i-1], C[i]: sum of cost[0..i-1]
        P = [0] * (n + 1)
        C = [0] * (n + 1)
        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        INF = float('inf')
        # dp[i]: min cost of splitting the first i elements, where each
        # subarray's k * index term is charged via the suffix cost C[n] - C[j]
        dp = [INF] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            for j in range(i):
                val = dp[j] + P[i] * (C[i] - C[j]) + k * (C[n] - C[j])
                if val < dp[i]:
                    dp[i] = val

        return dp[n]
