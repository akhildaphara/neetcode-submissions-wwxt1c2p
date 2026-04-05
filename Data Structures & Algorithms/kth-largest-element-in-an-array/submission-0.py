class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        opp = [-x for x in nums]
        heapq.heapify(opp)
        for i in range(0,k-1):
            heapq.heappop(opp)
        return -heapq.heappop(opp)

        