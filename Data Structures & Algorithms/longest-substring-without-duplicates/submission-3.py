class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        seen = set()
        ml = 0
        count = 0
        i = 0
        j= 0
        while j < len(s):
            if s[j] in seen:
                if ml < count:
                    ml = count
                count -= 1 
                frc = False # find repeating char
                while not frc:
                    if s[i] == s[j]:
                        seen.remove(s[i])
                        i+=1
                        count = j-i
                        break
                    seen.remove(s[i])
                    i+=1
            seen.add(s[j])
            count += 1
            j+=1
        if ml < count:
            return count
        return ml

        