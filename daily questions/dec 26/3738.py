class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 2:
            return n

       
        L = [1] * n
        R = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                L[i] = L[i - 1] + 1
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                R[i] = R[i + 1] + 1

        
        ans = max(1 + R[1], L[n - 2] + 1)

       
        for i in range(1, n - 1):
            if nums[i + 1] >= nums[i - 1]:
                cand = L[i - 1] + 1 + R[i + 1]
            else:
                cand = max(L[i - 1], R[i + 1]) + 1
            ans = max(ans, cand)

        return min(ans, n)
