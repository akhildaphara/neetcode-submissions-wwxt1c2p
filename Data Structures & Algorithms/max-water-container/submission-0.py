class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = len(heights)
        maxv = 0
        for i in range(l-1):
            for j in range(i+1, l):
                ht = min(heights[i], heights[j])
                wd = j-i
                vol = ht * wd
                if vol > maxv:
                    maxv = vol
        return maxv

        