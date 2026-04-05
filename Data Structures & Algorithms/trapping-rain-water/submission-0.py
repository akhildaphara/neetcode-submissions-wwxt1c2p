class Solution:
    def trap(self, height: List[int]) -> int:
        height = height + [0]
        l = len(height)
        ans = 0
        for i in range(1, l-1):
            cur = height[i]
            lh = max(height[:i])
            rh = max(height[i+1:])

            vol =  min(lh, rh) - cur
            print(vol)
            if vol>0:
                ans += vol
        return ans

        