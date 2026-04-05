class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        count = {x:0 for x in "balloon"}
        for c in text:
            if c not in count:
                continue
            count[c] = count[c] + 1
        count['l'] = count['l']//2
        count['o'] = count['o']//2

        low = min(count.values())
        return low