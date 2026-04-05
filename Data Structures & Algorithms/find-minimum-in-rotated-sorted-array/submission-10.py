class Solution:
    def findMin(self, nums: List[int]) -> int:
        fm = nums[0]
        ans = fm
        i,j = 0, len(nums) - 1 
        while i<=j:
            mid = (j+i)//2
            num = nums[mid]
            # check if we are in the first half
            if num >= fm:
                i = mid + 1
            else:
                j = mid - 1
            ans = min(ans, num)
        return ans
        
