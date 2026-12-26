class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        on = set()

        for b in bulbs:
            on ^= {b}   # add if absent, remove if present

        return sorted(on)
