from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        cs = defaultdict(int)
        ct = defaultdict(int)

        for c in s:
            cs[c] += 1
        for c in t:
            ct[c] += 1
        if len(cs) != len(ct):
            return False
        for k,v in cs.items():
            if ct[k] != v:
                return False
        return True

        