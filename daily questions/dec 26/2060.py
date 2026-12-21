class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        n1, n2 = len(s1), len(s2)
        memo = {}

        def dfs(i, j, diff):
            if i == n1 and j == n2:
                return diff == 0
            key = (i, j, diff)
            if key in memo:
                return memo[key]

            res = False

            # s1 has a number here: try every prefix of up to 3 digits
            if i < n1 and s1[i].isdigit():
                val = 0
                k = i
                while k < n1 and s1[k].isdigit() and k - i < 3:
                    val = val * 10 + int(s1[k])
                    k += 1
                    if dfs(k, j, diff + val):
                        res = True
                        break

            # s2 has a number here
            if not res and j < n2 and s2[j].isdigit():
                val = 0
                k = j
                while k < n2 and s2[k].isdigit() and k - j < 3:
                    val = val * 10 + int(s2[k])
                    k += 1
                    if dfs(i, k, diff - val):
                        res = True
                        break

            # s1 is ahead: a letter in s2 consumes one pending character
            if not res and diff > 0 and j < n2 and s2[j].isalpha():
                res = dfs(i, j + 1, diff - 1)

            # s2 is ahead: a letter in s1 consumes one pending character
            if not res and diff < 0 and i < n1 and s1[i].isalpha():
                res = dfs(i + 1, j, diff + 1)

            # aligned and both letters: they must match
            if (not res and diff == 0 and i < n1 and j < n2
                    and s1[i].isalpha() and s2[j].isalpha() and s1[i] == s2[j]):
                res = dfs(i + 1, j + 1, 0)

            memo[key] = res
            return res

        return dfs(0, 0, 0)
