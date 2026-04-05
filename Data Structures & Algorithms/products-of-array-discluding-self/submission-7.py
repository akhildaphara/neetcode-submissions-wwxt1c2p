import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        count = {x:0 for x in nums}
        for x in nums:
            count[x] = count.get(x,0) + 1
        if count.get(0, 0)>1:
            return [0 for x in nums]
        prod, prod_0 = 1, 1
        for x in nums:
            prod_0 *= x
            if x != 0:
                prod *= x
        res = [0] * len(nums)
        for i in range(len(nums)):
            num = nums[i]
            if num == 0:
                res[i] = prod
            else:
                res[i] = int(prod_0 / num)
            
        return res