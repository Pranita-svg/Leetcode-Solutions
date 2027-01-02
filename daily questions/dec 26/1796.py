class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        digits = sorted({int(c) for c in s if c.isdigit()})

        return digits[-2] if len(digits) >= 2 else -1
