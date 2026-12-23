class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        last = {}   # char last 1-based position
        cur = 0     #tot appeal of substrings ending here
        total = 0

        for i, c in enumerate(s, 1):
            cur += i - last.get(c, 0)
            last[c] = i
            total += cur

        return total
