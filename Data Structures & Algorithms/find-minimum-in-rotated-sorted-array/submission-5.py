class Solution:
    def findMin(self, nums: List[int]) -> int:
        # sm = min(nums[0], nums[-1])
        sm = nums[0]
        l,r = 0, len(nums)-1
        ans = sm
        while l<=r:
            mid = (l+r)//2
            print(mid)
            num = nums[mid]
            ans = min(ans, num)
            if num >= sm:
                l = mid+1
            else:
                r = mid-1
        return ans