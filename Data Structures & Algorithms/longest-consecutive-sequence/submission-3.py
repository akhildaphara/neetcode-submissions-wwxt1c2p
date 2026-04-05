class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        max = 0
        start = []
        for num in nums:
            if num-1 not in s:
                start.append(num)
        for num in start:
            cur = num+1
            count = 1
            while cur in s:
                count += 1
                cur += 1
            if max < count:
                max = count
        return max

        