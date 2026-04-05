class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        max = 0
        for num in nums:
            cur = num+1
            count = 1
            while cur in s:
                count += 1
                cur += 1
            if max < count:
                max = count
        return max

        