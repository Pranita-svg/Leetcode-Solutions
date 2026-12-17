class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)

        # L[i]: longest arithmetic subarray ending at i
        L = [1] * n
        L[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                L[i] = L[i - 1] + 1
            else:
                L[i] = 2

        # R[i]: longest arithmetic subarray starting at i
        R = [1] * n
        R[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                R[i] = R[i + 1] + 1
            else:
                R[i] = 2

        ans = max(L)

        # replace the first / last element: extend the other side
        ans = max(ans, R[1] + 1, L[n - 2] + 1)

        for i in range(1, n - 1):
            # extend one side only
            ans = max(ans, L[i - 1] + 1, R[i + 1] + 1)

            # join both sides through the replaced element
            diff = nums[i + 1] - nums[i - 1]
            if diff % 2 == 0:
                d = diff // 2
                a, b = L[i - 1], R[i + 1]
                # a side contributes its full run only if its difference is d;
                # otherwise it contributes just the single adjacent element
                left = a if (a == 1 or nums[i - 1] - nums[i - 2] == d) else 1
                right = b if (b == 1 or nums[i + 2] - nums[i + 1] == d) else 1
                ans = max(ans, left + 1 + right)

        return min(ans, n)
