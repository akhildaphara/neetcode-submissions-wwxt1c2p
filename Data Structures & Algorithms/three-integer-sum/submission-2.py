class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        ans = []
        for i in range(len(nums)-2):
            if i !=0 and nums[i-1]==nums[i]:
                continue
            pairs = self.findPair(nums[i+1:], -nums[i])
            print(nums[i], pairs)
            if len(pairs) > 0:
                for pair in pairs:
                    ans.append(pair + [nums[i]])
                # do something
        return ans

    def findPair(self, nums, target):
        # [0,1,2,3,4]
        pairs = []
        seen = set()
        required = set()
        for num in nums:
            if num in required and num not in seen:
                pairs.append([target-num, num])
                seen.add(num)
            else:
                required.add(target-num)
        return pairs