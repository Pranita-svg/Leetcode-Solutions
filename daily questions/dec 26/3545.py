class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        from collections import Counter

        freq = sorted(Counter(s).values(), reverse=True)
        # keep the k most frequent letters, delete all the others
        return sum(freq[k:])
