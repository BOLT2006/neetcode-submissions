class Solution:
    def mergeAlternately(self, s1: str, s2: str) -> str:
        res = ""
        min_len = min(len(s1), len(s2))
        longer = s1 if len(s1) > len(s2) else s2
        extra  = longer[min_len:]

        i = 0

        while i < min_len:
            res += s1[i] + s2[i]

            i += 1
        return res + extra


        