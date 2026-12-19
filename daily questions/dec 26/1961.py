class Solution(object):
    def isPrefixString(self, s, words):
       
        c = ""
        for w in words:
            c += w
            if c == s:
                return True
            if len(c) >= len(s):
                return False
        return False
