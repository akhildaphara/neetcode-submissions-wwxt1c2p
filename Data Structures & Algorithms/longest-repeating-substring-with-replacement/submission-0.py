from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        
        for i in range(len(s)):
            maxf = 0
            count = defaultdict(int)
            for j in range(i, len(s)):
                count[s[j]] += 1
                maxf = max(maxf, count[s[j]])
                print(maxf)
                ws = j-i+1
                if ws - maxf <= k:
                    res = max(res, ws)
                else:
                    break
        return res

                

        