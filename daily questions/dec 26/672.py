class Solution(object):
    def flipLights(self, n, presses):
        """
        :type n: int
        :type presses: int
        :rtype: int
        """
        n = min(n, 3)  # the first 3 bulbs determine all the others

        if presses == 0:
            return 1
        if presses == 1:
            return [2, 3, 4][n - 1]
        if presses == 2:
            return [2, 4, 7][n - 1]
        return [2, 4, 8][n - 1]
