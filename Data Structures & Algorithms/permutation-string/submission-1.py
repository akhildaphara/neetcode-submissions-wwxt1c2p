from collections import defaultdict
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        cs1 = {x:0 for x in s2}
        for c in s1:
            if c not in cs1:
                return False
            cs1[c] +=1
        cs2 = {x:0 for x in s2}
        i = 0
        s1l = len(s1)
        for j in range(len(s2)):
            cs2[s2[j]] += 1
            
            
            print(cs2)
            s2l = sum(cs2.values())
            if s1l<s2l:
                cs2[s2[i]] -= 1
                i +=1
            if s1l == s2l:
                print("eq", cs1, cs2)
                if cs1 == cs2:
                    return True
                cs2[s2[i]] -= 1
                i +=1
            
            
            
        return False
        
        