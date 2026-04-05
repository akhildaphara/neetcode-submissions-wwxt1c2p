class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        req = {}
        for i in range(len(nums)):
            num = nums[i]
            if num in req:
                return [req[num], i]
            else:
                req[target-num]= i
        return []

        