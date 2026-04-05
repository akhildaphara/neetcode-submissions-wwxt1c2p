class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        s = {}
        i = 0
        for num in nums:
            if num in s.keys():
                return [s[num], i]
            else:
                s[target-num] = i
            i +=1
         
        