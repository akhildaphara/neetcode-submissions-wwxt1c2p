from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        i = 0
        maxf = 0
        count = {x:0 for x in s}
        for j in range(len(s)):
            count[s[j]] += 1
            maxf = max(maxf, count[s[j]])
            ws = j-i+1
            print(count)
            while ws - maxf > k:
                # move i to the right
                count[s[i]] -= 1
                i+=1
                print('1',maxf)
                maxf = max(count.values())
                print('2',maxf)

                ws = j-i+1
            res = max(res, j-i+1)
        return res
        
        
        
        
        
        # brute force
        # res = 0
        # for i in range(len(s)):
        #     maxf = 0
        #     count = defaultdict(int)
        #     for j in range(i, len(s)):
        #         count[s[j]] += 1
        #         maxf = max(maxf, count[s[j]])
        #         ws = j-i+1
        #         if ws - maxf <= k:
        #             res = max(res, ws)
        #         else:
        #             break
        # return res

                

        