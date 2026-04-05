class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        l = len(nums)
        if l == 1:
            return nums[0]
        prod = 1
        for n in nums:
            prod = prod * n
        ans = max(prod, self.maxProduct(nums[1:]), self.maxProduct(nums[:-1])) 
        return ans

        