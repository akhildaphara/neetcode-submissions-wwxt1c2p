import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        dist = [[math.sqrt((x - 0)**2 + (y - 0)**2), [x,y]] for [x,y] in points]
        print(dist)
        heapq.heapify(dist)
        res =  []
        for i in range(0,k):
            res.append(heapq.heappop(dist)[1])
        return res
        