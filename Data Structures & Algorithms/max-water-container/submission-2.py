class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = len(heights)
        i = 0
        j = l-1
        vol = 0
        while j>i:
            ht = min(heights[i], heights[j])
            wd = j-i
            v = ht * wd
            if v>vol:
                vol = v
            if heights[i]<heights[j]:
                i += 1
            else:
                j -=1
        return vol


        