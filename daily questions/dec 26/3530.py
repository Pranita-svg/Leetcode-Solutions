import numpy as np

class Solution(object):
    def maxProfit(self, n, edges, score):
        """
        :type n: int
        :type edges: List[List[int]]
        :type score: List[int]
        :rtype: int
        """
        need = [0] * n   # bitmask of direct prerequisites
        for u, v in edges:
            need[v] |= 1 << u

        dp = np.full(1 << n, -1, dtype=np.int64)   # -1 = not reached
        dp[0] = 0
        layer = np.array([0], dtype=np.int64)      # masks of the current size

        for pos in range(1, n + 1):
            next_layer = []

            for v in range(n):
                bit = 1 << v
                # v is unused and all its prerequisites are used
                prev = layer[(layer & (need[v] | bit)) == need[v]]
                new = prev | bit

                next_layer.append(new[dp[new] < 0])   # record each mask once
                dp[new] = np.maximum(dp[new], dp[prev] + score[v] * pos)

            layer = np.concatenate(next_layer)

        return int(dp[(1 << n) - 1])
