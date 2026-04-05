class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        m = {'}':'{',']':'[',')':'('}
        open = set(['(', '[', '{'])
        close = set([')','}',']'])
        for c in s:
            if c in open:
                stack.append(c)
            if c in close:
                if len(stack) == 0:
                    return False
                p = stack.pop()
                print(p,c, m[c])
                if p not in open or p != m[c]:
                    return False
        if len(stack) != 0:
            return False
        return True
                


        