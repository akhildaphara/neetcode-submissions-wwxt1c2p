class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #max = [0] * k
        count = {x:0 for x in nums}
        # {2:3, 3:4, 1:1}
        for num in nums:
            count[num] += 1
        res = sorted(count, key=count.get, reverse=True)
        return res[:k]
        