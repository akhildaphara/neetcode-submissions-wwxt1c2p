class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        seen = set()
        ml = 0
        count = 0
        l, r = 0,0
        while r < len(s):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
            seen.add(s[r])
            ml = max(ml,r-l+1)
            r+=1
        return ml



        